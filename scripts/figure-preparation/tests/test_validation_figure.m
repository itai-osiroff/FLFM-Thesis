function tests = test_validation_figure
%TEST_VALIDATION_FIGURE Validation-camera comparison figure: crops, display, end to end.
tests = functiontests(localfunctions);
end

function setupOnce(testCase)
addpath(fileparts(fileparts(mfilename('fullpath'))));
addpath(fileparts(mfilename('fullpath')));
end

function testZoomCropUsesZeroBasedTopLeft(testCase)
image = reshape(1:200, 10, 20);
roi = struct('id', 1, 'xZeroBased', 3, 'yZeroBased', 2, 'width', 4, 'height', 5, 'color', 'orange');
verifyEqual(testCase, valfig.zoomCrop(image, roi), image(3:7, 4:7));
end

function testZoomCropRejectsRoiOutsideImage(testCase)
roi = struct('id', 2, 'xZeroBased', 18, 'yZeroBased', 0, 'width', 4, 'height', 2, 'color', 'cyan');
verifyError(testCase, @() valfig.zoomCrop(zeros(10, 20), roi), 'valfig:InvalidRoi');
end

function testValidationWindowIgnoresHotPixelAndAppliesGamma(testCase)
crop = repmat(linspace(0, 100, 100), 100, 1);
crop(50, 50) = 1e6;
settings = struct('lowPercentile', 0, 'highPercentile', 99, 'gamma', 0.5);
[mapped, window] = valfig.displayValidation(crop, settings);
verifyLessThan(testCase, window(2), 101);
verifyEqual(testCase, window(1), 0);
verifyEqual(testCase, mapped(50, 50), 1);
verifyEqual(testCase, mapped(1, 1), 0);
quarter = 0.25 * window(2);
[~, column] = min(abs(crop(1, :) - quarter));
verifyEqual(testCase, mapped(1, column), sqrt(crop(1, column) / window(2)), 'AbsTol', 1e-12);
end

function testValidationWindowRejectsFlatCrop(testCase)
settings = struct('lowPercentile', 1, 'highPercentile', 99, 'gamma', 1);
verifyError(testCase, @() valfig.displayValidation(ones(5), settings), 'valfig:FlatImage');
end

function testSetupRenderSelectEndToEnd(testCase)
[recipe, data] = triotest.dialogFixture();
parent = tempname; mkdir(parent);
cleanup = onCleanup(@() rmdir(parent, 's')); %#ok<NASGU>
recipe.presentation.display.roles.flfm.black = -2; recipe.presentation.display.roles.flfm.white = 3;
recipe.presentation.display.roles.thorcam.black = 0; recipe.presentation.display.roles.thorcam.white = 65535;
[trioRecipePath, dataRoot] = triotest.rawFixture(parent, recipe, data);
figureDir = fullfile(parent, 'validation-figure');

setupRecipe = validation_figure('setup', figureDir, trioRecipePath, dataRoot);
verifyTrue(testCase, isfile(fullfile(figureDir, 'validation-recipe.json')));
verifyEqual(testCase, setupRecipe.trio.recipeSha256, triofig.fileSha256(trioRecipePath));
roles = {setupRecipe.inputs.role};
verifyTrue(testCase, all(ismember({'thorcam', 'validation', 'workspace', 'localWorkspace'}, roles)));
verifyError(testCase, @() validation_figure('setup', figureDir, trioRecipePath, dataRoot), ...
    'valfig:RecipeExists');

result = validation_figure('render', figureDir, dataRoot);
verifyTrue(testCase, isfile(result.pdf));
verifyTrue(testCase, isfile(result.png));
manifest = jsondecode(fileread(fullfile(result.directory, 'manifest.json')));
verifyEqual(testCase, manifest.trioRecipeSha256, triofig.fileSha256(trioRecipePath));
verifyEqual(testCase, numel(manifest.zooms), 2);
verifyEqual(testCase, manifest.zooms(1).validation.height, 6);
verifyEqual(testCase, manifest.zooms(1).validation.width, 8);
verifyEqual(testCase, manifest.registration.validationTranslationXY(:).', [0, 0]);
verifyTrue(testCase, isfield(manifest.zooms(1), 'nccFinalVsValidation'));
assets = {'validation_zoom_1.png', 'validation_zoom_2.png', 'local_zoom_1.png', 'thorcam_zoom_2.png'};
for k = 1:numel(assets)
    verifyTrue(testCase, isfile(fullfile(result.directory, 'assets', assets{k})));
end
% The final-image insets equal the trio pipeline's own zooms for the same recipe.
trio = triofig.readRecipe(trioRecipePath);
prepared = triofig.preparePanels(data.globalImage, data.localImage, ...
    imread(fullfile(dataRoot, 'thorcam.tif')), imread(fullfile(dataRoot, 'validation.tif')), trio);
[~, zooms] = triofig.presentZooms(prepared, trio.presentation, trio.schemaVersion);
verifyEqual(testCase, imread(fullfile(result.directory, 'assets', 'local_zoom_1.png')), zooms.local_zoom_1);

% A changed input is refused rather than rendered.
imwrite(uint16(zeros(40, 50)), fullfile(dataRoot, 'validation.tif'));
verifyError(testCase, @() validation_figure('render', figureDir, dataRoot), 'valfig:ChangedInput');

selected = validation_figure('select', figureDir, result.generationId);
verifyTrue(testCase, isfile(selected.pdf));
index = jsondecode(fileread(fullfile(figureDir, 'figure-index.json')));
verifyEqual(testCase, index.selected, result.generationId);
end
