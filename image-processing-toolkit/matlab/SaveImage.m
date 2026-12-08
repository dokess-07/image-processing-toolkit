function []=SaveImage(img, filename)
% Save an image matrix to disk (default: output.png).
if nargin < 2
    filename='output.png';
end
imwrite(img, filename);
end
