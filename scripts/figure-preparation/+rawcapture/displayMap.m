function mapped = displayMap(values, window, gamma)
%DISPLAYMAP Map intensities to [0, 1] by a window [low, high] and a gamma.
%   Values outside the window are clipped; gamma < 1 lifts dim regions.
mapped = (double(values) - window(1)) / (window(2) - window(1));
mapped = min(max(mapped, 0), 1) .^ gamma;
end
