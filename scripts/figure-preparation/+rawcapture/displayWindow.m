function [low, high] = displayWindow(values, lowPercentile, highPercentile)
%DISPLAYWINDOW Intensity window from two percentiles of VALUES, so isolated
%   hot pixels do not set the display range.
low = triofig.percentileValue(values, lowPercentile);
high = triofig.percentileValue(values, highPercentile);
if high <= low
    error('rawcapture:FlatImage', 'The display window is empty (%g to %g).', low, high);
end
end
