function [Black_White]=Noir_Blanc(h,l)
Black_White=image_Noir(h,l);
for i=1:size(Black_White,1)
    for j=1:size(Black_White,2)
        Black_White(i,j)=mod(i+j,2);
    end
end
end