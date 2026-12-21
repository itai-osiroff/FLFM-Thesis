# FLFM system schematic, Chung + Guo style

> **Status:** active
>
> **Reviewed:** 2026-12-21 (panel (b) offsets renamed to Delta z_im; sign checked against fig:axial-parallax)

A TikZ system schematic of our instrument. On 2026-12-21 the author chose to place it in
Appendix C: it is `overleaf/figures/appC/system-schematic.tex`, input in
`overleaf/main/d_system_details.tex` as Figure C.1 (`fig:app-system`) at the
start of the Optical layout section. Appendix figures fall outside the page budget.
The thesis copy and `flfm-system.tex` here are identical: edit one and copy it
over the other. `preview.tex` uses 11 pt and fontspec, as the thesis does, so
the preview's label spacing matches the thesis.

## Files

- `flfm-system.tex`: the figure body. It uses only `arrows.meta`, the TikZ
  library that `overleaf/misc/my-general.tex` loads, so it could be `\input`
  in the same way as `figures/ch03/flfm-full-path.tex`.
- `preview.tex`: standalone wrapper. Build it with `xelatex preview.tex`.
- `preview.pdf`, `preview.png`: the current render. Render the PNG with
  Ghostscript (`gswin64c -sDEVICE=png16m -r200 -dTextAlphaBits=4
  -dGraphicsAlphaBits=4`). MiKTeX's `pdftoppm` draws small filled circles
  as half circles and drops some rectangle edges, although the PDF is correct.

## Style sources

- Panel (a) follows Chung et al. 2019, *Optica* 6, 647, Fig. 1
  (`literature/C4c/`). It shares that figure's unfolded light path, thin lens
  ellipses, pale filled beam, dashed planes, focal-length axis and group
  brackets.
- Panel (b) follows the inset of Guo et al. 2019, *Opt. Express* 27, 25573,
  Fig. 1a: emitters at three depths coded by colour through the Fourier lens and
  the lenslets. The rays come from a paraxial trace in the TikZ code. The spot
  in view $k$ is displaced by $-y_k f_{MLA}\Delta z/f_{FL}^2$, so the panel
  shows the parallax of `sec:factors-of-n`.

## Style choices

- Labels sit in two rows, one above and one below the path. Each label is a
  name, with its value in small gray text underneath. The focal-length axis
  shows symbols only, as in Chung et al.
- The colours are colour-blind safe: emission green (RGB 46,139,87),
  excitation and $+\Delta z$ blue (0,114,178), $-\Delta z$ vermilion
  (213,94,0). Views are orange, as in the Chapter 3 figures.
- Panel (b) ends in three enlarged views (top, central, bottom). Every view
  blurs the defocused emitters, and only the off-axis views shift them. The
  enlargement is a single factor, `\G`, so within the insets blur and shift
  keep their true ratio.

## Content sources

The part values come from `overleaf/main/d_system_details.tex` (Appendix C) and
Chapter 3, Section B1. They are the objective ($40\times$, $NA$ 0.75,
$f_{obj}=5$ mm), the 250 mm tube lens ($M=50$), the 750 mm Fourier lens
($D_{proj}=22.5$ mm), the emission filters, the 3 mm pitch lenslets with
$f_{MLA}=55$ mm, the 400/150 mm camera relay ($M_{cam}=0.375$), the 488 nm
laser with its line filter and 250 mm expanding lens, the DMSP490L short-pass
dichroic, the flip mirror with the 300 mm lens to the conventional camera, and
the validation objective with its 100 mm lens.

## Open points before any use

1. **Dichroic geometry (decided 2026-12-21: keep unfolded).** The author
   chose not to fold the drawing: folding complicates it without adding
   anything. In the drawing the emission passes the dichroic, while on the
   bench the short-pass dichroic reflects it. A caption should say the
   dichroic only marks where the excitation joins.
2. **Placement (decided 2026-12-21: Appendix C).** Figure 3.3 stays as it
   is in Chapter 3.
3. **Panel (b) sign convention (checked 2026-12-21).** Panel (b) is drawn
   in the native image plane, so its offsets are $\pm\Delta z_{im}$, the
   image-space defocus of Appendix B, which is $M^2$ times the sample offset.
   A ray-matrix check of the objective and tube lens ($f=5$ and $250$ mm)
   shows that an emitter 0.01 mm farther from the objective images 25 mm
   nearer the tube lens, so farther from the Fourier lens. Axial magnification
   keeps the direction. So $+\Delta z_{im}$ is an emitter farther from the
   objective: the out-of-focus emitter of `fig:axial-parallax`, which draws it
   $\Delta z$ behind the focal plane, away from the optics. The legend and the
   caption now say this in terms of the sample.
4. Not to scale. Seven lenslets are drawn across the pupil image, while the
   bench fits 7.5. The camera relay is drawn wider than 0.375.
