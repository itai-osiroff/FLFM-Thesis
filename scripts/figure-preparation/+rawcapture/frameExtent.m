function [rows, columns] = frameExtent(grid, marginPixels, imageSize)
%FRAMEEXTENT One-based rows and columns of the whole view grid plus a margin,
%   clipped to an image of size IMAGESIZE ([rows, columns]).
[firstRows, firstColumns] = rawcapture.viewCell(grid, 1, 1);
[lastRows, lastColumns] = rawcapture.viewCell(grid, grid.views, grid.views);
rows = max(1, firstRows(1) - marginPixels):min(imageSize(1), lastRows(end) + marginPixels);
columns = max(1, firstColumns(1) - marginPixels):min(imageSize(2), lastColumns(end) + marginPixels);
end
