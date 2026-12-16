function [mapped, window] = displayValidation(crop, settings)
%DISPLAYVALIDATION Percentile window and gamma for the registered validation crop.
% settings: lowPercentile, highPercentile (0..100) and gamma. One window is
% set over the whole common-field crop, so the insets share it with the full
% panel. Percentiles keep isolated hot pixels from setting the range.

crop = double(crop);
low = triofig.percentileValue(crop, settings.lowPercentile);
high = triofig.percentileValue(crop, settings.highPercentile);
if ~(high > low)
    error('valfig:FlatImage', 'The validation crop has no intensity range in the chosen window.');
end
mapped = min(max((crop - low) ./ (high - low), 0), 1) .^ settings.gamma;
window = [low, high];
end
