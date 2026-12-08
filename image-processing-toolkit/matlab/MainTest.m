% Demo script - run from the repository root or from the matlab/ folder.
addpath(fileparts(mfilename('fullpath')));
Chemin=fullfile(fileparts(mfilename('fullpath')),'..','assets','sample.png');
Matrice=lectureImage(Chemin);

figure; imshow(inverser(Matrice));              title('Inverse');
figure; imshow(flipH(Matrice));                 title('Horizontal flip');
figure; imshow(PoserV(Matrice,Matrice));        title('Vertical stack');
figure; imshow(PoserH(Matrice,Matrice));        title('Horizontal stack');
figure; imshow(symetrieH(Matrice));             title('Symmetry H');
figure; imshow(symetrieV(Matrice));             title('Symmetry V');
figure; imshow(uint8(grayscale(Matrice)));      title('Grayscale');

% Other checks:
% disp(Luminance(Noir_Blanc(50,60)))
% disp(Contrast(Noir_Blanc(50,60)))
% disp(Profondeur(Noir_Blanc(50,60)))
