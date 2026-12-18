function result = validation_figure(action, varargin)
%VALIDATION_FIGURE Validation-camera comparison for the zoom insets of a trio figure.
%
%   recipe = validation_figure('setup', figureDir, trioRecipePath, dataRoot)
%       Writes figureDir/validation-recipe.json: the trio recipe it builds on
%       (path and SHA-256), the SHA-256 of every input it reads, and the
%       validation display settings. Refuses to overwrite an existing recipe.
%   gen = validation_figure('render', figureDir, dataRoot)
%       Checks every input against its recorded hash, then writes a new
%       generation (figure.pdf, figure.png, assets/, recipe copy,
%       manifest.json). Columns: the conventional image, the image after the
%       global stage, the final image, and the validation camera. The first
%       row is the common field with the trio's zoom boxes; each further row
%       is one zoom inset.
%   sel = validation_figure('select', figureDir, generationId)
%       Verifies the generation's hashes and copies it to figureDir/selected.
%
%   Everything up to the display comes from the trio pipeline unchanged:
%   triofig.preparePanels registers the validation capture to the global-stage
%   image with the trio recipe's saved transform and crops all four images to
%   the same common field, and triofig.presentZooms gives the three trio
%   columns exactly as in the thesis figure. Only the validation display is
%   set here (a percentile window over the common field, then gamma). The
%   reconstruction is read from its saved workspaces, never rerun.
switch lower(char(action))
    case 'setup'
        result = setupFigure(varargin{:});
    case 'render'
        result = renderFigure(varargin{:});
    case 'select'
        result = selectFigure(varargin{:});
    otherwise
        error('valfig:UnknownAction', 'Unknown action "%s".', char(action));
end
end

% ---------------------------------------------------------------- setup
function recipe = setupFigure(figureDir, trioRecipePath, dataRoot)
if ~isfolder(figureDir)
    mkdir(figureDir);
end
figureDir = canonical(figureDir);
recipePath = fullfile(figureDir, 'validation-recipe.json');
if isfile(recipePath)
    error('valfig:RecipeExists', 'A recipe already exists at %s; edit it instead.', recipePath);
end
trioRecipePath = canonical(trioRecipePath);
trio = triofig.readRecipe(trioRecipePath);
paths = inputPaths(trio);
roles = fieldnames(paths);
inputs = repmat(struct('role', '', 'relativePath', '', 'sha256', ''), numel(roles), 1);
for k = 1:numel(roles)
    path = fullfile(dataRoot, paths.(roles{k}));
    if ~isfile(path)
        error('valfig:MissingInput', 'Required input is missing: %s', path);
    end
    inputs(k) = struct('role', roles{k}, 'relativePath', paths.(roles{k}), ...
        'sha256', triofig.fileSha256(path));
end
recipe = struct();
recipe.schemaVersion = 1;
recipe.status = 'proposed';
recipe.sceneId = trio.sceneId;
recipe.trio = struct('recipePath', repositoryRelative(trioRecipePath), ...
    'recipeSha256', triofig.fileSha256(trioRecipePath), ...
    'note', ['Registration, common-field crop, zoom boxes and the display of the three ' ...
    'trio columns all come from this recipe.']);
recipe.inputs = inputs;
recipe.validationDisplay = struct('lowPercentile', 0.5, 'highPercentile', 99.99, 'gamma', 1, ...
    'note', 'One window over the whole common-field crop, shared by the full panel and the insets.');
recipe.layout = defaultLayout();
writeJson(recipePath, recipe);
end

% --------------------------------------------------------------- render
function result = renderFigure(figureDir, dataRoot)
figureDir = canonical(figureDir);
recipePath = fullfile(figureDir, 'validation-recipe.json');
recipe = jsondecode(fileread(recipePath));
trioRecipePath = resolveRepositoryPath(recipe.trio.recipePath);
requireHash(trioRecipePath, recipe.trio.recipeSha256);
paths = struct();
for k = 1:numel(recipe.inputs)
    item = recipe.inputs(k);
    paths.(item.role) = fullfile(dataRoot, item.relativePath);
    requireHash(paths.(item.role), item.sha256);
end
trio = triofig.readRecipe(trioRecipePath);
globalWorkspace = load(paths.workspace, 'average_rectified_global_image');
localWorkspace = load(paths.localWorkspace, 'average_rectified_image');
prepared = triofig.preparePanels(globalWorkspace.average_rectified_global_image, ...
    localWorkspace.average_rectified_image, imread(paths.thorcam), imread(paths.validation), trio);
[panels, zooms] = triofig.presentZooms(prepared, trio.presentation, trio.schemaVersion);

factor = trio.presentation.upsampleFactor;
if isfield(recipe, 'validationRefinement')
    prepared.crops.validation = refineValidation(prepared.crops.validation, recipe.validationRefinement);
end
[validationMapped, window] = valfig.displayValidation(prepared.crops.validation, recipe.validationDisplay);
panels.validation = toUint8(imresize(validationMapped, factor, 'nearest'));
rois = trio.presentation.zoomRois;
zoomRecords = repmat(struct('id', 0, 'validation', struct('height', 0, 'width', 0), ...
    'nccFinalVsValidation', 0, 'nccGlobalVsValidation', 0, 'nccConventionalVsValidation', 0), numel(rois), 1);
raw = struct();
for name = {'thorcam', 'global', 'local', 'validation'}
    raw.(name{1}) = imresize(prepared.crops.(name{1}), factor, 'nearest');
end
for k = 1:numel(rois)
    id = rois(k).id;
    zooms.(sprintf('validation_zoom_%d', id)) = valfig.zoomCrop(panels.validation, rois(k));
    reference = valfig.zoomCrop(raw.validation, rois(k));
    zoomRecords(k) = struct('id', id, ...
        'validation', struct('height', rois(k).height, 'width', rois(k).width), ...
        'nccFinalVsValidation', ncc(valfig.zoomCrop(raw.local, rois(k)), reference), ...
        'nccGlobalVsValidation', ncc(valfig.zoomCrop(raw.global, rois(k)), reference), ...
        'nccConventionalVsValidation', ncc(valfig.zoomCrop(raw.thorcam, rois(k)), reference));
end

[generationDir, generationId] = newGeneration(figureDir);
mkdir(fullfile(generationDir, 'assets'));
copyfile(recipePath, fullfile(generationDir, 'validation-recipe.json'));
assetNames = {'thorcam_downsampled.png', 'global_average.png', 'local_average.png', ...
    'validation_panel.png'};
assetImages = {panels.thorcam, panels.global, panels.local, panels.validation};
for k = 1:numel(rois)
    for name = {'thorcam', 'global', 'local', 'validation'}
        assetNames{end + 1} = sprintf('%s_zoom_%d.png', name{1}, rois(k).id); %#ok<AGROW>
        assetImages{end + 1} = zooms.(sprintf('%s_zoom_%d', name{1}, rois(k).id)); %#ok<AGROW>
    end
end
for k = 1:numel(assetNames)
    path = fullfile(generationDir, 'assets', assetNames{k});
    imwrite(assetImages{k}, path, 'png');
    triofig.canonicalizePng(path);
end
layout = recipe.layout;
writeLayout(fullfile(generationDir, 'latex', 'validation-layout.tex'), layout, panels, rois);
compileFigure(generationDir);

manifest = struct();
manifest.generationId = generationId;
manifest.createdUtc = char(datetime('now', 'TimeZone', 'UTC', 'Format', 'yyyy-MM-dd''T''HH:mm:ss''Z'''));
manifest.sceneId = recipe.sceneId;
manifest.recipeSha256 = triofig.fileSha256(recipePath);
manifest.trioRecipePath = recipe.trio.recipePath;
manifest.trioRecipeSha256 = recipe.trio.recipeSha256;
manifest.inputs = recipe.inputs;
manifest.registration = prepared.registration;
manifest.crop = prepared.crop;
if isfield(recipe, 'validationRefinement')
    manifest.validationRefinement = recipe.validationRefinement;
end
manifest.validationWindow = window;
manifest.validationDisplay = recipe.validationDisplay;
manifest.zooms = zoomRecords;
manifest.nccNote = ['Normalized cross-correlation of the registered, undisplayed crops inside each ' ...
    'zoom box, against the validation crop. A diagnostic only; the figure is judged visually.'];
manifest.repository = triofig.repositoryRecord();
manifest.matlab = version;
names = [{'figure.pdf', 'figure.png', 'validation-recipe.json', 'latex/validation-layout.tex'}, ...
    cellfun(@(n) ['assets/' n], assetNames, 'UniformOutput', false)];
manifest.outputs = outputRecords(generationDir, names);
writeJson(fullfile(generationDir, 'manifest.json'), manifest);

index = readIndex(figureDir);
index.generations{end + 1} = generationId;
writeJson(fullfile(figureDir, 'figure-index.json'), index);
result = struct('generationId', generationId, 'directory', generationDir, ...
    'pdf', fullfile(generationDir, 'figure.pdf'), 'png', fullfile(generationDir, 'figure.png'), ...
    'zooms', zoomRecords);
end

function refined = refineValidation(crop, refinement)
% Optional correction of the trio registration, for the validation column only:
% scale about the centre of the common-field crop, then shift, in pixels of
% the global-stage grid. The trio recipe and its three columns are untouched.
[height, width] = size(crop);
scale = refinement.scale;
shift = refinement.shiftXY;
transform = affine2d([scale, 0, 0; 0, scale, 0; ...
    (1 - scale) * width / 2 + shift(1), (1 - scale) * height / 2 + shift(2), 1]);
refined = imwarp(crop, transform, 'linear', 'OutputView', imref2d([height, width]));
end

% --------------------------------------------------------------- select
function result = selectFigure(figureDir, generationId)
figureDir = canonical(figureDir);
generationId = char(generationId);
if isempty(regexp(generationId, '^[A-Za-z0-9_-]+$', 'once'))
    error('valfig:NotSelectable', 'Invalid generation ID.');
end
source = fullfile(figureDir, 'generations', generationId);
manifest = jsondecode(fileread(fullfile(source, 'manifest.json')));
for k = 1:numel(manifest.outputs)
    out = manifest.outputs(k);
    if ~strcmp(triofig.fileSha256(fullfile(source, out.name)), out.sha256)
        error('valfig:ChangedGeneration', 'Output %s no longer matches its hash.', out.name);
    end
end
destination = fullfile(figureDir, 'selected');
if isfolder(destination)
    rmdir(destination, 's');
end
copyfile(source, destination);
index = readIndex(figureDir);
index.selected = generationId;
writeJson(fullfile(figureDir, 'figure-index.json'), index);
result = struct('generationId', generationId, 'pdf', fullfile(destination, 'figure.pdf'));
end

% -------------------------------------------------------------- drawing
function layout = defaultLayout()
% Four columns of the thesis trio template at the thesis text width
% (14.5 cm): 4 x 3.2 cm plus three 0.5 cm column gaps, two insets per column.
layout = struct('mainWidthCm', 3.2, 'zoomWidthCm', 1.5, ...
    'titles', {{'\shortstack{Conventional\strut\\image\strut}', '\shortstack{After global\strut\\alignment\strut}', ...
    '\shortstack{After local\strut\\refinement (final)\strut}', '\shortstack{Validation\strut\\camera\strut}'}}, ...
    'note', ['Typeset with the thesis trio template (trio-comparison-template.tex), ' ...
    'so fonts, boxes and inset placement match the Chapter 5 figures.']);
end

function writeLayout(path, layout, panels, rois)
% Same inset geometry as replay_trio_figure's writeTexLayout, for four columns.
mainWidth = layout.mainWidthCm;
reference = panels.global;
insets = cell(1, numel(rois));
for k = 1:numel(rois)
    roi = rois(k);
    x = roi.xZeroBased / size(reference, 2) * mainWidth;
    y = (size(reference, 1) - roi.yZeroBased - roi.height) / size(reference, 1) * mainWidth;
    width = roi.width / size(reference, 2) * mainWidth;
    height = roi.height / size(reference, 1) * mainWidth * (size(reference, 1) / size(reference, 2));
    insets{k} = sprintf('%.6f/%.6f/%.6f/%.6f/%s/%d', x, y, width, height, roi.color, roi.id);
end
files = {'thorcam_downsampled.png', 'global_average.png', 'local_average.png', 'validation_panel.png'};
prefixes = {'thorcam', 'global', 'local', 'validation'};
aspect = size(reference, 1) / size(reference, 2);
columns = cell(1, 4);
for k = 1:4
    columns{k} = sprintf('%s/%s/%s/%.6f', files{k}, prefixes{k}, layout.titles{k}, aspect);
end
folder = fileparts(path);
if ~isfolder(folder), mkdir(folder); end
fid = fopen(path, 'w');
if fid < 0
    error('valfig:WriteFailure', 'Cannot write %s.', path);
end
fprintf(fid, '%% Generated by validation_figure.m from validation-recipe.json and the trio recipe.\n');
fprintf(fid, '\\TrioComparisonFigure\n    {../assets}\n    {%.6f}\n    {%.6f}\n    {%s}\n    {%s}\n', ...
    mainWidth, layout.zoomWidthCm, strjoin(insets, ','), strjoin(columns, ','));
fclose(fid);
end

function compileFigure(generationDir)
% pdflatex through the trio preview compiler, then a 300 dpi PNG via pdftoppm.
latex = fullfile(generationDir, 'latex');
copyfile(fullfile(repoRoot(), 'candidate-outputs', 'figures-source', 'trio-comparison-template.tex'), ...
    fullfile(latex, 'trio-comparison-template.tex'));
mkdir(fullfile(generationDir, 'build'));
copyfile(fullfile(latex, 'validation-layout.tex'), fullfile(latex, 'trio-layout.tex'));
record = triofig.compilePreview(generationDir, 'pdflatex');
delete(fullfile(latex, 'trio-layout.tex'));
if ~strcmp(record.status, 'complete')
    error('valfig:CompileFailure', 'LaTeX failed (see build/compiler.log): %s', record.error);
end
movefile(fullfile(generationDir, 'preview.pdf'), fullfile(generationDir, 'figure.pdf'));
% Ghostscript draws the thin box strokes over the images cleanly; pdftoppm
% doubles some edges, so it is only the fallback.
pdf = fullfile(generationDir, 'figure.pdf');
png = fullfile(generationDir, 'figure.png');
[status, output] = system(sprintf(['gswin64c -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=png16m -r300 ' ...
    '-dTextAlphaBits=4 -dGraphicsAlphaBits=4 -sOutputFile="%s" "%s"'], png, pdf));
if status ~= 0
    [status, output] = system(sprintf('pdftoppm -png -r 300 -singlefile "%s" "%s"', ...
        pdf, fullfile(generationDir, 'figure')));
end
if status ~= 0
    error('valfig:RasterFailure', 'Could not rasterize the figure: %s', output);
end
end

% -------------------------------------------------------------- helpers
function paths = inputPaths(trio)
% The captures and workspaces replay reads, less the main FLFM capture: its
% pixels do not enter any panel.
input = trio.input;
paths = struct('thorcam', input.thorcamCaptureRelativePath, ...
    'validation', input.validationCaptureRelativePath, ...
    'workspace', input.workspaceRelativePath);
if trio.schemaVersion >= 5
    paths.localWorkspace = input.localWorkspaceRelativePath;
else
    paths.localWorkspace = input.workspaceRelativePath;
end
end

function value = ncc(a, b)
a = double(a(:)) - mean(a(:));
b = double(b(:)) - mean(b(:));
value = sum(a .* b) / sqrt(sum(a .^ 2) * sum(b .^ 2));
end

function image = toUint8(image)
image = uint8(round(min(max(image, 0), 1) * 255));
end

function requireHash(path, expected)
if ~isfile(path)
    error('valfig:MissingInput', 'Required input is missing: %s', path);
end
if ~strcmpi(triofig.fileSha256(path), expected)
    error('valfig:ChangedInput', 'Input no longer matches its recorded hash: %s', path);
end
end

function [directory, id] = newGeneration(figureDir)
stamp = char(datetime('now', 'TimeZone', 'UTC', 'Format', 'yyyyMMdd''T''HHmmssSSS''Z'''));
token = char(java.util.UUID.randomUUID);
id = sprintf('%s-%s', stamp, token(1:8));
directory = fullfile(figureDir, 'generations', id);
mkdir(directory);
end

function index = readIndex(figureDir)
path = fullfile(figureDir, 'figure-index.json');
if isfile(path)
    index = jsondecode(fileread(path));
    if isempty(index.generations)
        index.generations = {};
    elseif ~iscell(index.generations)
        index.generations = cellstr(index.generations);
    end
else
    index = struct('selected', '', 'generations', {{}});
end
end

function records = outputRecords(directory, names)
records = struct('name', names, 'sha256', '');
for k = 1:numel(names)
    records(k).sha256 = triofig.fileSha256(fullfile(directory, names{k}));
end
end

function relative = repositoryRelative(path)
root = repoRoot();
if startsWith(lower(path), lower([root filesep]))
    relative = strrep(path(numel(root) + 2:end), '\', '/');
else
    relative = strrep(path, '\', '/');
end
end

function path = resolveRepositoryPath(path)
if isempty(regexp(path, '^([A-Za-z]:|/|\\)', 'once'))
    path = fullfile(repoRoot(), strrep(path, '/', filesep));
end
end

function writeJson(path, value)
fid = fopen(path, 'w');
fprintf(fid, '%s\n', jsonencode(value, 'PrettyPrint', true));
fclose(fid);
end

function root = repoRoot()
root = fileparts(fileparts(fileparts(mfilename('fullpath'))));
end

function path = canonical(path)
path = char(java.io.File(char(path)).getCanonicalPath());
end
