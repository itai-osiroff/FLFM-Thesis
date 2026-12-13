<#
.SYNOPSIS
  Build the blue-marked thesis for the supervisor's read: every change since a
  base commit in blue, deleted text hidden.

.DESCRIPTION
  Exports the base commit's overleaf/ and copies the current overleaf/ sources
  into build/blue-diff/, flattens and diffs them with latexdiff, marks the two
  abstracts (defined in the preamble, which latexdiff does not mark) as new,
  and builds the result with the project's latexmk setup. Never touches
  overleaf/ itself. Output: build/blue-diff/thesis-blue-<date>.pdf.

  latexdiff is run with Strawberry Perl: MiKTeX's latexdiff.exe wrapper picks
  Git Bash's Perl, which lacks Algorithm::Diff.

.PARAMETER Base
  The commit the supervisor annotated. Default 3ace27b (PDF sent 2026-12-03).

.PARAMETER Plain
  Build with the markup in black instead of blue, for the text check against
  overleaf/thesis.pdf (output thesis-plain-<date>.pdf).
#>
param(
    [string]$Base = '3ace27b',
    [switch]$Plain
)
$ErrorActionPreference = 'Stop'

$repo = (git rev-parse --show-toplevel).Trim()
Set-Location $repo
$perl = 'C:\Strawberry\perl\bin\perl.exe'
$latexdiff = 'C:\Program Files\MiKTeX\scripts\latexdiff\latexdiff'
foreach ($p in @($perl, $latexdiff)) {
    if (-not (Test-Path $p)) { throw "Not found: $p" }
}

$out = Join-Path $repo 'build\blue-diff'
$old = Join-Path $out 'old'
$new = Join-Path $out 'new'
foreach ($d in @($old, $new)) {
    if (Test-Path $d) { Remove-Item -Recurse -Force $d -Confirm:$false }
}
New-Item -ItemType Directory -Force $old | Out-Null

# 1. The base commit's LaTeX project.
$tar = Join-Path $out 'base.tar'
git archive -o $tar $Base overleaf
if ($LASTEXITCODE -ne 0) { throw "git archive $Base failed" }
tar -xf $tar -C $old
if ($LASTEXITCODE -ne 0) { throw "tar failed on $tar" }

# 2. The current sources, without build artifacts.
Copy-Item -Recurse (Join-Path $repo 'overleaf') $new
$artifacts = 'aux','bbl','bcf','blg','fdb_latexmk','fls','glg','glo','gls','ist',
             'lof','log','nlg','not','ntn','out','pdf','run.xml','synctex.gz','toc','xdv'
foreach ($ext in $artifacts) {
    Remove-Item -Force -ErrorAction SilentlyContinue (Join-Path $new "thesis.$ext")
}
Get-ChildItem -Recurse $new -Filter *.aux | Remove-Item -Force

# 3. Flatten and diff. TikZ pictures are swapped whole, changed equations are
#    colored whole, graphics are not boxed (a deleted figure must not show),
#    and the trio-figure macros take numbers and paths that must stay unmarked.
$preamble = Join-Path $repo 'scripts\blue-diff-preamble.tex'
$diffTex = Join-Path $new 'thesis-blue.tex'
# Start-Process hands the files to latexdiff directly, so its UTF-8 output
# (the Hebrew part) is kept byte for byte; a PowerShell 5.1 pipeline would
# re-encode it.
$oldTex = Join-Path $old 'overleaf\thesis.tex'
$newTex = Join-Path $new 'thesis.tex'
$errFile = Join-Path $out 'latexdiff.err'
$ldArgs = "`"$latexdiff`" --flatten --type=CFONT `"--preamble=$preamble`" " +
          "--math-markup=whole --graphics-markup=none " +
          "--exclude-textcmd=TrioProfile,TrioProfileImage " +
          "`"--config=PICTUREENV=(?:picture|DIFnomarkup|tikzpicture)[\w\d*@]*`" " +
          "`"$oldTex`" `"$newTex`""
$proc = Start-Process -FilePath $perl -ArgumentList $ldArgs -NoNewWindow -Wait -PassThru `
    -RedirectStandardOutput $diffTex -RedirectStandardError $errFile
if ($proc.ExitCode -ne 0) { throw "latexdiff failed; see $errFile" }

# 4. Both abstracts were placeholders at the base commit, and they live in the
#    preamble, which latexdiff leaves unmarked: color them whole.
$tex = [IO.File]::ReadAllText($diffTex)
$color = if ($Plain) { 'black' } else { 'blue' }
$tex = $tex -replace '(?m)^\\abstractEnglish\{(?=\r?$)', "\abstractEnglish{\color{$color}"
# The Hebrew abstract is left unmarked: the class sets it so that a color
# there misses the text and leaks into the pages after it (checked 2026-12-12).
# The class prints the abstract text without a group around it, so the color
# would carry on through the whole thesis: reset it at the closing brace of
# each abstract (a line holding only "}").
$tex = [regex]::Replace($tex, '(?s)(\\abstractEnglish\{\\color\{\w+\}.*?)^\}(?=\r?$)', '$1\normalcolor}', [Text.RegularExpressions.RegexOptions]::Multiline)
if ($Plain) {
    $tex = $tex.Replace('\providecommand{\DIFadd}[1]{{\protect\color{blue}#1}}',
                        '\providecommand{\DIFadd}[1]{#1}')
}
# Deleted text is hidden. Remove each deleted block outright, rather than
# defining \DIFdel empty: \DIFdelend is a control word, so it swallows the
# space after it, and "the\DIFdelbegin \DIFdel{se}\DIFdelend  shifted" would
# print "theshifted". Only the body is touched; deleted commands inside a
# block are already commented out by latexdiff.
$split = $tex.IndexOf('\begin{document}')
$head = $tex.Substring(0, $split)
$body = $tex.Substring($split)
# latexdiff can open a block with \DIFdelbegin and close it with \DIFdelendFL
# (around floats), so match either form, up to the nearest end marker.
$body = [regex]::Replace($body, '(?s)\\DIFdelbegin(?:FL)?(?![A-Za-z]) ?.*?\\DIFdelend(?:FL)?(?![A-Za-z]) ?', '')
$tex = $head + $body

# The trio-profile macro's later arguments (numbers, paths) sit on their own
# lines, so latexdiff marks them as text inside a new figure. Unwrap them,
# from each live \TrioProfile line up to the figure's \caption.
$lines = $tex -split "`n"
$inTrio = $false
for ($i = 0; $i -lt $lines.Count; $i++) {
    if ($lines[$i] -match '^\s*(\\DIFaddbeginFL\s*)?\\TrioProfile\{') { $inTrio = $true; continue }
    if ($inTrio) {
        if ($lines[$i] -match '\\caption') { $inTrio = $false; continue }
        $lines[$i] = $lines[$i] -replace '\{\\DIFaddFL\{([^{}]*)\}\}', '{$1}'
    }
}
$tex = $lines -join "`n"
[IO.File]::WriteAllText($diffTex, $tex, (New-Object Text.UTF8Encoding $false))

# 5. Build with the project's latexmk setup (XeLaTeX, Biber, makeglossaries).
$mk = Start-Process -FilePath 'latexmk' -ArgumentList '-interaction=nonstopmode thesis-blue' `
    -WorkingDirectory $new -NoNewWindow -Wait -PassThru `
    -RedirectStandardOutput (Join-Path $out 'build.out') -RedirectStandardError (Join-Path $out 'build.err')
$code = $mk.ExitCode
$errors = Select-String -Path (Join-Path $new 'thesis-blue.log') -Pattern '^!' -ErrorAction SilentlyContinue
if ($code -ne 0 -or $errors) {
    $errors | Select-Object -First 10 | ForEach-Object { Write-Host $_.Line }
    throw "latexmk failed (exit $code); see $new\thesis-blue.log"
}

# 6. Copy the PDF out with the date.
$name = if ($Plain) { 'thesis-plain' } else { 'thesis-blue' }
$pdf = Join-Path $out ("{0}-{1}.pdf" -f $name, (Get-Date -Format 'yyyy-MM-dd'))
Copy-Item (Join-Path $new 'thesis-blue.pdf') $pdf
$undef = Select-String -Path (Join-Path $new 'thesis-blue.log') -Pattern 'undefined' -ErrorAction SilentlyContinue
Write-Host "Built $pdf"
if ($undef) { Write-Host "Warnings mentioning 'undefined':"; $undef | Select-Object -First 10 | ForEach-Object { Write-Host "  $($_.Line)" } }
