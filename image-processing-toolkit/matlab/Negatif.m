function [Neg_imag]=Negatif(Img)
Neg_imag=Img;
for i=1:size(Neg_imag,1)
    for j=1:size(Neg_imag,2)
        if Neg_imag(i,j)==0
            Neg_imag(i,j)=1;
        else
            Neg_imag(i,j)=0;
        end
    end
end
end