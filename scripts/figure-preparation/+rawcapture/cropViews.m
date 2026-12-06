function [crops, boxes] = cropViews(frame, grid, views, window)
%CROPVIEWS The same in-view window cut from several views of a raw frame.
%   VIEWS is a struct array with fields row and column. WINDOW.columnOffset
%   and WINDOW.rowOffset are the one-based position of the window's top-left
%   pixel inside a view cell, and WINDOW.sizePixels its side. CROPS holds one
%   double image per view; BOXES holds one [column, row, width, height]
%   sensor rectangle (one-based) per view.
crops = cell(1, numel(views));
boxes = zeros(numel(views), 4);
side = window.sizePixels;
for k = 1:numel(views)
    [rows, columns] = rawcapture.viewCell(grid, views(k).row, views(k).column);
    r = window.rowOffset - 1 + (1:side);
    c = window.columnOffset - 1 + (1:side);
    if window.rowOffset < 1 || window.columnOffset < 1 || r(end) > numel(rows) || c(end) > numel(columns)
        error('rawcapture:BadWindow', 'The %d-pixel window at (%d, %d) leaves the %d-pixel view cell.', ...
            side, window.columnOffset, window.rowOffset, numel(rows));
    end
    if rows(r(end)) > size(frame, 1) || columns(c(end)) > size(frame, 2) || rows(1) < 1 || columns(1) < 1
        error('rawcapture:BadWindow', 'View (%d, %d) leaves the sensor.', views(k).row, views(k).column);
    end
    crops{k} = double(frame(rows(r), columns(c)));
    boxes(k, :) = [columns(c(1)), rows(r(1)), side, side];
end
end
