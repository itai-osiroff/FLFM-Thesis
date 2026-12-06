function reduced = blockMean(image, factor)
%BLOCKMEAN Downsample by averaging FACTOR x FACTOR blocks; a partial block
%   at the bottom or right edge is dropped.
image = double(image);
rows = floor(size(image, 1) / factor) * factor;
columns = floor(size(image, 2) / factor) * factor;
image = image(1:rows, 1:columns);
reduced = reshape(image, factor, rows / factor, factor, columns / factor);
reduced = squeeze(mean(mean(reduced, 1), 3));
reduced = reshape(reduced, rows / factor, columns / factor);
end
