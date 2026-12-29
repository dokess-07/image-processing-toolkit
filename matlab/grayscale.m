function [img_gris]=grayscale(imageRGB)
% Lightness method: gray = (max(R,G,B) + min(R,G,B)) / 2
n=size(imageRGB,1);
m=size(imageRGB,2);
img_gris=zeros(n,m);
for i=1:n
    for j=1:m
        pixel=double(squeeze(imageRGB(i,j,:)));
        img_gris(i,j)=(max(pixel)+min(pixel))/2;
    end
end
end
