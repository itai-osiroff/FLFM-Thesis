function result = raw_capture_figure(action, varargin)
%RAW_CAPTURE_FIGURE Recipe-driven figure of one raw FLFM sensor frame.
%
%   recipe = raw_capture_figure('setup', figureDir, dataRoot, captureRelativePath)
%       Writes figureDir/raw-capture-recipe.json with the thesis view grid
%       (Appendix C), default display settings, the centre view and one edge
%       view, and the SHA-256 of the capture. Edit the recipe by hand (views,
%       window, crosshair, display), then render. Refuses to overwrite an
%       existing recipe.
%   gen = raw_capture_figure('render', figureDir, dataRoot)
%       Checks the capture against its recorded hash and writes a new
%       generation (figure.pdf, figure.png, recipe copy, manifest.json):
%       (a) the frame over the whole view grid, one display window for all
%       views, the view cells outlined and the two crop windows boxed;
%       (b), (c) the same in-view window in the two chosen views, enlarged,
%       with a crosshair at the same position in both and an object-space
%       scale bar.
%   sel = raw_capture_figure('select', figureDir, generationId)
%       Verifies the generation's hashes and copies it to figureDir/selected.
%
%   The frame is shown as recorded (no dark subtraction); the display window
%   is set by percentiles, so the dark offset and isolated hot pixels do not
%   set the range. DATAROOT is the acquisition folder outside Git (for
%   example images_output\16_6_26). Nothing here runs or reads the
%   reconstruction: the figure shows sensor data only.
switch lower(char(action))
    case 'setup'
        result = setupFigure(varargin{:});
    case 'render'
        result = renderFigure(varargin{:});
    case 'select'
        result = selectFigure(varargin{:});
    otherwise
        error('rawcapture:UnknownAction', 'Unknown action "%s".', char(action));
end
end

% ---------------------------------------------------------------- setup
function recipe = setupFigure(figureDir, dataRoot, captureRelativePath)
if ~isfolder(figureDir)
    mkdir(figureDir);
end
figureDir = canonical(figureDir);
recipePath = fullfile(figureDir, 'raw-capture-recipe.json');
if isfile(recipePath)
    error('rawcapture:RecipeExists', 'A recipe already exists at %s; edit it instead.', recipePath);
end
capturePath = fullfile(dataRoot, captureRelativePath);
if ~isfile(capturePath)
    error('rawcapture:MissingInput', 'No capture at %s.', capturePath);
end
recipe = struct();
recipe.schemaVersion = 1;
recipe.status = 'proposed';
recipe.input = struct('captureRelativePath', strrep(char(captureRelativePath), '\', '/'), ...
    'captureSha256', triofig.fileSha256(capturePath));
recipe.grid = struct('centerColumn', 2723, 'centerRow', 2346, 'pitchPixels', 400, 'views', 7, ...
    'note', ['Zero-based (x, y) centre of the centre view, pitch and views per side: the grid ' ...
    'shared by all thesis acquisitions (Appendix C). Cells follow algo extract_views ' ...
    '(moment_images/im_process.py, pinned commit 2d2ba07).']);
recipe.frame = struct('marginPixels', 300, 'downsample', 4, 'lowPercentile', 1, ...
    'highPercentile', 99.7, 'gamma', 0.5);
recipe.views = struct('row', {4, 4}, 'column', {4, 7}, 'label', {'Center view', 'Edge view'});
recipe.window = struct('columnOffset', 141, 'rowOffset', 141, 'sizePixels', 120);
recipe.crosshair = struct('column', 60, 'row', 60);
recipe.crops = struct('lowPercentile', 1, 'highPercentile', 99.9, 'gamma', 0.7);
recipe.scaleBar = struct('objectPixelMicrometers', 1.99, 'lengthMicrometers', 50, ...
    'note', 'Object-space pixel p from Appendix C (design table) and Appendix B.');
recipe.layout = struct('widthCentimeters', 14.5, 'heightCentimeters', 9.4, ...
    'titleFontSize', 9, 'labelFontSize', 8, ...
    'note', 'Thesis text width (iitthesis MSc: A4, 2.5 cm margins, 1.5 cm binding), so the figure is included at 1:1.');
writeJson(recipePath, recipe);
end

% --------------------------------------------------------------- render
function result = renderFigure(figureDir, dataRoot)
figureDir = canonical(figureDir);
recipePath = fullfile(figureDir, 'raw-capture-recipe.json');
recipe = jsondecode(fileread(recipePath));
capturePath = fullfile(dataRoot, recipe.input.captureRelativePath);
if ~strcmp(triofig.fileSha256(capturePath), recipe.input.captureSha256)
    error('rawcapture:ChangedInput', 'The capture no longer matches the recipe hash: %s.', capturePath);
end
frame = imread(capturePath);
grid = recipe.grid;

[rows, columns] = rawcapture.frameExtent(grid, recipe.frame.marginPixels, size(frame));
region = double(frame(rows, columns));
[low, high] = rawcapture.displayWindow(region, recipe.frame.lowPercentile, recipe.frame.highPercentile);
factor = recipe.frame.downsample;
overview = rawcapture.displayMap(rawcapture.blockMean(region, factor), [low, high], recipe.frame.gamma);

[crops, boxes] = rawcapture.cropViews(frame, grid, recipe.views, recipe.window);
both = [crops{:}];
[cropLow, cropHigh] = rawcapture.displayWindow(both, recipe.crops.lowPercentile, recipe.crops.highPercentile);
shown = cellfun(@(c) rawcapture.displayMap(c, [cropLow, cropHigh], recipe.crops.gamma), crops, ...
    'UniformOutput', false);

[generationDir, generationId] = newGeneration(figureDir);
copyfile(recipePath, fullfile(generationDir, 'raw-capture-recipe.json'));
drawFigure(generationDir, recipe, overview, rows, columns, shown, boxes);

manifest = struct();
manifest.generationId = generationId;
manifest.createdUtc = char(datetime('now', 'TimeZone', 'UTC', 'Format', 'yyyy-MM-dd''T''HH:mm:ss''Z'''));
manifest.recipeSha256 = triofig.fileSha256(recipePath);
manifest.inputs = struct('dataRoot', char(dataRoot), 'capture', fileRecord(capturePath));
manifest.display = struct('frameWindow', [low, high], 'cropWindow', [cropLow, cropHigh], ...
    'frameRows', [rows(1), rows(end)], 'frameColumns', [columns(1), columns(end)], ...
    'cropBoxesColumnRowWidthHeight', boxes);
manifest.repository = repositoryRecord();
manifest.matlab = version;
manifest.outputs = outputRecords(generationDir, {'figure.pdf', 'figure.png', 'raw-capture-recipe.json'});
writeJson(fullfile(generationDir, 'manifest.json'), manifest);

index = readIndex(figureDir);
index.generations{end + 1} = generationId;
writeJson(fullfile(figureDir, 'figure-index.json'), index);
result = struct('generationId', generationId, 'directory', generationDir, ...
    'pdf', fullfile(generationDir, 'figure.pdf'), 'png', fullfile(generationDir, 'figure.png'));
end

% --------------------------------------------------------------- select
function result = selectFigure(figureDir, generationId)
figureDir = canonical(figureDir);
generationId = char(generationId);
if isempty(regexp(generationId, '^[A-Za-z0-9_-]+$', 'once'))
    error('rawcapture:NotSelectable', 'Invalid generation ID.');
end
source = fullfile(figureDir, 'generations', generationId);
manifest = jsondecode(fileread(fullfile(source, 'manifest.json')));
for k = 1:numel(manifest.outputs)
    out = manifest.outputs(k);
    if ~strcmp(triofig.fileSha256(fullfile(source, out.name)), out.sha256)
        error('rawcapture:ChangedGeneration', 'Output %s no longer matches its hash.', out.name);
    end
end
destination = fullfile(figureDir, 'selected');
if isfolder(destination)
    rmdir(destination, 's');
end
copyfile(source, destination);
index = readIndex(figureDir);
index.selected = generationId;
writeJson(fullfile(figureDir, 'figure-index.json'), index);
result = struct('generationId', generationId, 'pdf', fullfile(destination, 'figure.pdf'));
end

% -------------------------------------------------------------- drawing
function drawFigure(generationDir, recipe, overview, rows, columns, shown, boxes)
colors = {hex('#eb6834'), hex('#2a78d6')};
gridColor = [0.62, 0.62, 0.60];
grid = recipe.grid;
factor = recipe.frame.downsample;
page = layoutSettings(recipe);

figureHandle = figure('Visible', 'off', 'Color', 'w', 'Units', 'centimeters', ...
    'Position', [0, 0, page.widthCentimeters, page.heightCentimeters]);
cleanup = onCleanup(@() close(figureHandle));
layout = tiledlayout(figureHandle, 2, 3, 'TileSpacing', 'compact', 'Padding', 'compact');

% (a) the frame, in sensor pixel coordinates.
ax = nexttile(layout, 1, [2, 2]);
xData = columns(1) + (factor - 1) / 2 + [0, size(overview, 2) - 1] * factor;
yData = rows(1) + (factor - 1) / 2 + [0, size(overview, 1) - 1] * factor;
image(ax, 'XData', xData, 'YData', yData, 'CData', repmat(overview, 1, 1, 3));
axis(ax, 'image');
set(ax, 'YDir', 'reverse', 'XTick', [], 'YTick', [], 'Box', 'on', ...
    'XLim', [columns(1) - 0.5, columns(end) + 0.5], 'YLim', [rows(1) - 0.5, rows(end) + 0.5]);
hold(ax, 'on');
[firstRows, firstColumns] = rawcapture.viewCell(grid, 1, 1);
[lastRows, lastColumns] = rawcapture.viewCell(grid, grid.views, grid.views);
top = firstRows(1) - 0.5;
bottom = lastRows(end) + 0.5;
left = firstColumns(1) - 0.5;
right = lastColumns(end) + 0.5;
for k = 0:grid.views
    x = left + k * grid.pitchPixels;
    y = top + k * grid.pitchPixels;
    plot(ax, [x, x], [top, bottom], '-', 'Color', gridColor, 'LineWidth', 0.6);
    plot(ax, [left, right], [y, y], '-', 'Color', gridColor, 'LineWidth', 0.6);
end
for k = 1:size(boxes, 1)
    rectangle(ax, 'Position', [boxes(k, 1) - 0.5, boxes(k, 2) - 0.5, boxes(k, 3), boxes(k, 4)], ...
        'EdgeColor', colors{k}, 'LineWidth', 1.2);
end
hold(ax, 'off');
title(ax, '(a) Raw sensor frame', 'FontSize', page.titleFontSize, 'FontWeight', 'normal');

% (b), (c) the same window in two views.
letters = {'(b)', '(c)'};
for k = 1:numel(shown)
    ax = nexttile(layout, 3 * k);
    image(ax, repmat(shown{k}, 1, 1, 3));
    axis(ax, 'image');
    set(ax, 'XTick', [], 'YTick', [], 'Box', 'on', 'LineWidth', 1.5, ...
        'XColor', colors{k}, 'YColor', colors{k});
    hold(ax, 'on');
    drawCrosshair(ax, recipe.crosshair, recipe.window.sizePixels, colors{k});
    if k == numel(shown)
        drawScaleBar(ax, recipe.scaleBar, recipe.window.sizePixels, page.labelFontSize);
    end
    hold(ax, 'off');
    v = recipe.views(k);
    title(ax, sprintf('%s %s (%d, %d)', letters{k}, v.label, v.row, v.column), ...
        'FontSize', page.titleFontSize, 'FontWeight', 'normal');
end
exportgraphics(figureHandle, fullfile(generationDir, 'figure.pdf'), 'ContentType', 'vector');
exportgraphics(figureHandle, fullfile(generationDir, 'figure.png'), 'Resolution', 300);
end

function drawCrosshair(ax, crosshair, side, color)
% Four arms with a gap, so the structure under the crosshair stays visible.
gap = side * 0.05;
arm = side * 0.12;
x = crosshair.column;
y = crosshair.row;
segments = [x - gap - arm, x - gap, y, y; x + gap, x + gap + arm, y, y; ...
    x, x, y - gap - arm, y - gap; x, x, y + gap, y + gap + arm];
for s = 1:4
    plot(ax, segments(s, 1:2), segments(s, 3:4), '-', 'Color', color, 'LineWidth', 1.2);
end
end

function drawScaleBar(ax, bar, side, fontSize)
lengthPixels = bar.lengthMicrometers / bar.objectPixelMicrometers;
x1 = side * 0.94;
x0 = x1 - lengthPixels;
y = side * 0.92;
plot(ax, [x0, x1], [y, y], '-', 'Color', 'w', 'LineWidth', 2.5);
text(ax, (x0 + x1) / 2, y - side * 0.04, sprintf('%g %sm', bar.lengthMicrometers, char(181)), ...
    'Color', 'w', 'FontSize', fontSize, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom');
end

function page = layoutSettings(recipe)
% Drawn at the thesis text width, so LaTeX includes it at 1:1 and the font
% sizes are the printed sizes. Defaults: iitthesis MSc layout, A4 with
% 2.5 cm margins and a 1.5 cm binding offset, 14.5 cm of text width.
page = struct('widthCentimeters', 14.5, 'heightCentimeters', 9.4, ...
    'titleFontSize', 9, 'labelFontSize', 8);
if isfield(recipe, 'layout')
    names = fieldnames(page);
    for k = 1:numel(names)
        if isfield(recipe.layout, names{k})
            page.(names{k}) = recipe.layout.(names{k});
        end
    end
end
end

% -------------------------------------------------------------- helpers
function [directory, id] = newGeneration(figureDir)
stamp = char(datetime('now', 'TimeZone', 'UTC', 'Format', 'yyyyMMdd''T''HHmmssSSS''Z'''));
token = char(java.util.UUID.randomUUID);
id = sprintf('%s-%s', stamp, token(1:8));
directory = fullfile(figureDir, 'generations', id);
mkdir(directory);
end

function index = readIndex(figureDir)
path = fullfile(figureDir, 'figure-index.json');
if isfile(path)
    index = jsondecode(fileread(path));
    if isempty(index.generations)
        index.generations = {};
    elseif ~iscell(index.generations)
        index.generations = cellstr(index.generations);
    end
else
    index = struct('selected', '', 'generations', {{}});
end
end

function records = outputRecords(directory, names)
records = struct('name', names, 'sha256', '');
for k = 1:numel(names)
    records(k).sha256 = triofig.fileSha256(fullfile(directory, names{k}));
end
end

function record = fileRecord(path)
record = struct('path', char(path), 'sha256', triofig.fileSha256(path));
end

function record = repositoryRecord()
[status, head] = system(sprintf('git -C "%s" rev-parse HEAD', repoRoot()));
[~, dirty] = system(sprintf('git -C "%s" status --porcelain -- scripts/figure-preparation', repoRoot()));
if status ~= 0
    head = 'unknown';
end
record = struct('revision', strtrim(head), 'figureToolsModified', ~isempty(strtrim(dirty)));
end

function writeJson(path, value)
fid = fopen(path, 'w');
fprintf(fid, '%s\n', jsonencode(value, 'PrettyPrint', true));
fclose(fid);
end

function root = repoRoot()
root = fileparts(fileparts(fileparts(mfilename('fullpath'))));
end

function path = canonical(path)
path = char(java.io.File(char(path)).getCanonicalPath());
end

function rgb = hex(code)
rgb = sscanf(code(2:end), '%2x%2x%2x', [1, 3]) / 255;
end
