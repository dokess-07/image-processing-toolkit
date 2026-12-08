function [Lumi]=Luminance(img)
% Mean pixel value of the image.
Lumi=sum(sum(img))/(size(img,1)*size(img,2));
end
