function [rows, columns] = viewCell(grid, viewRow, viewColumn)
%VIEWCELL One-based sensor rows and columns of one view of the grid.
%   GRID.centerColumn and GRID.centerRow are the zero-based (x, y) pixel of
%   the centre view, as in Appendix C and in algo's extract_views
%   (moment_images/im_process.py, pinned commit 2d2ba07): a view k steps from
%   the centre is centred k*pitch away and covers the zero-based half-open
%   slice [centre - pitch/2, centre + pitch/2). VIEWROW counts from the top,
%   VIEWCOLUMN from the left, both from 1.
n = grid.views;
if n < 1 || mod(n, 2) ~= 1 || n ~= round(n)
    error('rawcapture:BadGrid', 'The grid needs an odd number of views per side, not %g.', n);
end
if any([viewRow, viewColumn] < 1) || any([viewRow, viewColumn] > n)
    error('rawcapture:BadView', 'View (%d, %d) is outside the %dx%d grid.', viewRow, viewColumn, n, n);
end
d = grid.pitchPixels;
middle = (n + 1) / 2;
x = grid.centerColumn + (viewColumn - middle) * d;
y = grid.centerRow + (viewRow - middle) * d;
half = floor(d / 2);
odd = mod(d, 2);
rows = (y - half:y + half - 1 + odd) + 1;
columns = (x - half:x + half - 1 + odd) + 1;
end
