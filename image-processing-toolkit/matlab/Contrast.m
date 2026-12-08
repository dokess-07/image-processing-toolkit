function [Var]=Contrast(img)
N=size(img,1)*size(img,2);
Var=0;
Moy=Luminance(img);
for i=1:size(img,1)
    for j=1:size(img,2)
        Var=Var+(1/N)*(img(i,j)-Moy)^2;
    end
end
end