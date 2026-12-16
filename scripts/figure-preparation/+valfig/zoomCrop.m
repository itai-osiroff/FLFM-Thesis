function crop = zoomCrop(image, roi)
%ZOOMCROP Crop a zoom ROI given as a zero-based top-left corner, width and height.
% Same convention as triofig.extractZooms, for any panel (validation included).

rows = roi.yZeroBased + (1:roi.height);
columns = roi.xZeroBased + (1:roi.width);
if rows(1) < 1 || columns(1) < 1 || rows(end) > size(image, 1) || columns(end) > size(image, 2)
    error('valfig:InvalidRoi', 'Zoom ROI %d falls outside the %dx%d panel.', ...
        roi.id, size(image, 1), size(image, 2));
end
crop = image(rows, columns);
end
