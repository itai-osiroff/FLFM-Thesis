function tests = test_raw_capture_figure
%TEST_RAW_CAPTURE_FIGURE Raw-capture figure: grid geometry, crops, display, end to end.
tests = functiontests(localfunctions);
end

function setupOnce(testCase)
addpath(fileparts(fileparts(mfilename('fullpath'))));
testCase.TestData.root = tempname;
mkdir(testCase.TestData.root);
end

function teardownOnce(testCase)
if isfolder(testCase.TestData.root)
    rmdir(testCase.TestData.root, 's');
end
end

function testViewCellMatchesAlgoExtraction(testCase)
% algo extract_views: zero-based slice [y - d/2, y + d/2) around
% centre + (k - n//2) * d. One-based, the centre view of a 3x3 grid with
% centre (x, y) = (700, 600) and pitch 100 covers rows 551..650.
grid = sceneGrid();
[rows, columns] = rawcapture.viewCell(grid, 2, 2);
verifyEqual(testCase, rows, 551:650);
verifyEqual(testCase, columns, 651:750);
[rows, columns] = rawcapture.viewCell(grid, 1, 3);
verifyEqual(testCase, rows, 451:550);
verifyEqual(testCase, columns, 751:850);
end

function testViewCellRejectsEvenGridAndOutOfRange(testCase)
grid = sceneGrid();
grid.views = 4;
verifyError(testCase, @() rawcapture.viewCell(grid, 1, 1), 'rawcapture:BadGrid');
verifyError(testCase, @() rawcapture.viewCell(sceneGrid(), 4, 1), 'rawcapture:BadView');
end

function testFrameExtentAddsMarginAndClips(testCase)
grid = sceneGrid();
[rows, columns] = rawcapture.frameExtent(grid, 20, [1400, 1600]);
verifyEqual(testCase, rows([1, end]), [451 - 20, 750 + 20]);
verifyEqual(testCase, columns([1, end]), [551 - 20, 850 + 20]);
[rows, ~] = rawcapture.frameExtent(grid, 1000, [1400, 1600]);
verifyEqual(testCase, rows([1, end]), [1, 1400]);
end

function testCropsComeFromTheRightViewsAtTheSameWindow(testCase)
grid = sceneGrid();
frame = syntheticFrame();
window = struct('columnOffset', 21, 'rowOffset', 31, 'sizePixels', 30);
views = struct('row', {2, 2}, 'column', {2, 3});
[crops, boxes] = rawcapture.cropViews(frame, grid, views, window);
verifyEqual(testCase, size(crops{1}), [30, 30]);
verifyEqual(testCase, boxes(1, :), [651 + 20, 551 + 30, 30, 30]);
verifyEqual(testCase, boxes(2, :), [751 + 20, 551 + 30, 30, 30]);
% The dot sits at in-view (column 30, row 40) in the centre view and three
% pixels to the right in the edge view; in crop coordinates (10, 10) and (13, 10).
[~, index] = max(crops{1}(:));
[row, column] = ind2sub(size(crops{1}), index);
verifyEqual(testCase, [column, row], [10, 10]);
[~, index] = max(crops{2}(:));
[row, column] = ind2sub(size(crops{2}), index);
verifyEqual(testCase, [column, row], [13, 10]);
end

function testCropOutsideTheCellIsRejected(testCase)
window = struct('columnOffset', 90, 'rowOffset', 1, 'sizePixels', 20);
views = struct('row', 2, 'column', 2);
verifyError(testCase, @() rawcapture.cropViews(syntheticFrame(), sceneGrid(), views, window), ...
    'rawcapture:BadWindow');
end

function testDisplayWindowIgnoresHotPixel(testCase)
frame = syntheticFrame();
[low, high] = rawcapture.displayWindow(frame, 1, 99.7);
verifyLessThan(testCase, high, 1000);
verifyGreaterThanOrEqual(testCase, low, 0);
mapped = rawcapture.displayMap(frame, [low, high], 0.5);
verifyEqual(testCase, max(mapped(:)), 1);
verifyEqual(testCase, min(mapped(:)), 0);
verifyEqual(testCase, rawcapture.displayMap(0.25, [0, 1], 0.5), 0.5, 'AbsTol', 1e-12);
end

function testBlockMeanAveragesWholeBlocks(testCase)
image = reshape(1:36, 6, 6);
reduced = rawcapture.blockMean(image, 3);
verifyEqual(testCase, size(reduced), [2, 2]);
verifyEqual(testCase, reduced(1, 1), mean(image(1:3, 1:3), 'all'));
verifyEqual(testCase, size(rawcapture.blockMean(ones(7, 8), 3)), [2, 2]);
end

function testEndToEndSetupRenderSelect(testCase)
[figureDir, dataRoot] = writeScene(testCase, 'e2e');
recipe = raw_capture_figure('setup', figureDir, dataRoot, 'main/frame.tiff');
verifyEqual(testCase, recipe.input.captureSha256, ...
    triofig.fileSha256(fullfile(dataRoot, 'main', 'frame.tiff')));
recipe.grid = sceneGrid();
recipe.frame.marginPixels = 20;
recipe.frame.downsample = 2;
recipe.views = struct('row', {2, 2}, 'column', {2, 3}, 'label', {'Centre view', 'Edge view'});
recipe.window = struct('columnOffset', 21, 'rowOffset', 31, 'sizePixels', 30);
recipe.crosshair = struct('column', 10, 'row', 10);
recipe.scaleBar = struct('objectPixelMicrometers', 2, 'lengthMicrometers', 20);
writeRecipe(figureDir, recipe);
generation = raw_capture_figure('render', figureDir, dataRoot);
verifyTrue(testCase, isfile(generation.pdf));
manifest = jsondecode(fileread(fullfile(generation.directory, 'manifest.json')));
verifyEqual(testCase, manifest.inputs.capture.sha256, recipe.input.captureSha256);
verifyEqual(testCase, {manifest.outputs.name}, ...
    {'figure.pdf', 'figure.png', 'raw-capture-recipe.json'});
selected = raw_capture_figure('select', figureDir, generation.generationId);
verifyTrue(testCase, isfile(selected.pdf));
% Drawn at the recipe's text width, so LaTeX includes it at about 1:1.
% exportgraphics trims the white margin, so the PDF is at most that wide.
widthCm = pdfWidthCentimeters(generation.pdf);
verifyLessThanOrEqual(testCase, widthCm, recipe.layout.widthCentimeters + 0.05);
verifyGreaterThan(testCase, widthCm, 0.75 * recipe.layout.widthCentimeters);
end

function testRenderRefusesChangedCapture(testCase)
[figureDir, dataRoot] = writeScene(testCase, 'changed');
recipe = raw_capture_figure('setup', figureDir, dataRoot, 'main/frame.tiff');
recipe.grid = sceneGrid();
writeRecipe(figureDir, recipe);
frame = syntheticFrame();
frame(1, 1) = 7;
imwrite(frame, fullfile(dataRoot, 'main', 'frame.tiff'));
verifyError(testCase, @() raw_capture_figure('render', figureDir, dataRoot), ...
    'rawcapture:ChangedInput');
end

% -------------------------------------------------------------- helpers
function widthCm = pdfWidthCentimeters(path)
fid = fopen(path, 'r');
bytes = fread(fid, Inf, '*char').';
fclose(fid);
box = regexp(bytes, '/MediaBox\s*\[\s*([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s*\]', 'tokens', 'once');
values = str2double(box);
widthCm = (values(3) - values(1)) / 72 * 2.54;
end

function grid = sceneGrid()
grid = struct('centerColumn', 700, 'centerRow', 600, 'pitchPixels', 100, 'views', 3);
end

function frame = syntheticFrame()
% 3x3 views of known brightness on a dark background, one hot pixel, and a
% bright dot that moves three pixels between the centre and the right view.
frame = 84 * ones(1400, 1600, 'uint16');
grid = sceneGrid();
levels = [100, 300, 100; 300, 500, 300; 100, 300, 100];
for r = 1:3
    for c = 1:3
        [rows, columns] = rawcapture.viewCell(grid, r, c);
        frame(rows, columns) = levels(r, c);
    end
end
[rows, columns] = rawcapture.viewCell(grid, 2, 2);
frame(rows(40), columns(30)) = 900;
[rows, columns] = rawcapture.viewCell(grid, 2, 3);
frame(rows(40), columns(33)) = 900;
frame(5, 5) = 47000;
end

function [figureDir, dataRoot] = writeScene(testCase, name)
dataRoot = fullfile(testCase.TestData.root, name, 'data');
figureDir = fullfile(testCase.TestData.root, name, 'figure');
mkdir(fullfile(dataRoot, 'main'));
mkdir(figureDir);
imwrite(syntheticFrame(), fullfile(dataRoot, 'main', 'frame.tiff'));
end

function writeRecipe(figureDir, recipe)
fid = fopen(fullfile(figureDir, 'raw-capture-recipe.json'), 'w');
fprintf(fid, '%s\n', jsonencode(recipe, 'PrettyPrint', true));
fclose(fid);
end
