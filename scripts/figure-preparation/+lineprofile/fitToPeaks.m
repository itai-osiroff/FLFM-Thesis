function [startXY, endXY, peaksXY] = fitToPeaks(image, startXY, endXY, maxDistance, minRelative)
%FITTOPEAKS Move a segment so that it passes through the bead peaks near it.
%   The cross-correlation offset (lineprofile.localOffset) moves a whole
%   window, so a segment moved by it can still pass 1 px beside a bead: the
%   aberration displaces neighbouring beads by slightly different amounts.
%   This finds the local intensity maxima of IMAGE (after a sigma-0.6 px
%   Gaussian smoothing, refined to sub-pixel precision by a parabola in x
%   and y) that lie along the segment and within MAXDISTANCE px of it, keeps
%   those at least MINRELATIVE of the brightest one, and fits a line through
%   them (least squares on the distance from the segment, weighted by peak
%   intensity). With one peak the segment is only translated across its
%   direction. The fitted segment keeps the length and midpoint position
%   along the original; PEAKSXY lists the peaks used ([column, row] rows).
%   With no peak the segment is returned unchanged.
if nargin < 4 || isempty(maxDistance)
    maxDistance = 2;
end
if nargin < 5 || isempty(minRelative)
    minRelative = 0.3;
end
startXY = double(startXY(:)).';
endXY = double(endXY(:)).';
lengthPixels = norm(endXY - startXY);
along = (endXY - startXY) / lengthPixels;
across = [-along(2), along(1)];

smoothed = imgaussfilt(double(image), 0.6);
[rows, columns] = find(imregionalmax(smoothed));
inside = rows > 1 & columns > 1 & rows < size(smoothed, 1) & columns < size(smoothed, 2);
rows = rows(inside);
columns = columns(inside);
peaks = zeros(0, 5);  % t, q, value, x, y
for k = 1:numel(rows)
    r = rows(k);
    c = columns(k);
    x = c + vertex(smoothed(r, c - 1), smoothed(r, c), smoothed(r, c + 1));
    y = r + vertex(smoothed(r - 1, c), smoothed(r, c), smoothed(r + 1, c));
    offset = [x, y] - startXY;
    t = offset * along.';
    q = offset * across.';
    if t >= -0.5 && t <= lengthPixels + 0.5 && abs(q) <= maxDistance
        peaks(end + 1, :) = [t, q, smoothed(r, c), x, y]; %#ok<AGROW>
    end
end
if ~isempty(peaks)
    peaks = peaks(peaks(:, 3) >= minRelative * max(peaks(:, 3)), :);
end
peaksXY = peaks(:, 4:5);
if isempty(peaks)
    return
end

if size(peaks, 1) == 1
    shiftAt = @(t) peaks(1, 2) + 0 * t;
else
    w = sqrt(peaks(:, 3));
    design = [ones(size(peaks, 1), 1), peaks(:, 1)];
    coefficients = (design .* w) \ (peaks(:, 2) .* w);
    shiftAt = @(t) coefficients(1) + coefficients(2) * t;
end
newStart = startXY + shiftAt(0) * across;
newEnd = startXY + lengthPixels * along + shiftAt(lengthPixels) * across;
middle = (newStart + newEnd) / 2;
direction = (newEnd - newStart) / norm(newEnd - newStart);
startXY = middle - lengthPixels / 2 * direction;
endXY = middle + lengthPixels / 2 * direction;
end

function delta = vertex(a, b, c)
denominator = a - 2 * b + c;
if denominator < 0
    delta = 0.5 * (a - c) / denominator;
else
    delta = 0;
end
end
