% =========================================================
% DCConstruction - Código base
% (objetivo/ancho/alto/maxz/cupo vienen en los tests)
% =========================================================

% ----- Interfaz del visualizador [NO MODIFICAR] -----
#show ancho/1.
#show alto/1.
#show colocacion/5.
#show bloque/3.
#show color_superior/3.

% ----- Capas y dominios genéricos [NO MODIFICAR] -----
% maxz vendrá en los tests; por defecto asumimos al menos Z=0 si no lo dan:
capa(0..maxz).

% Dimensiones vendrán en el test: ancho(W). alto(H). 
celda(X,Y) :- ancho(W), alto(H), X=0..W-1, Y=0..H-1.

% Colores disponibles (en Desafío 1 usarán solo amarillo; en Desafío2/Desafío 3 usarán todos)
color(amarillo; azul; rojo; verde).

% ------------------------------------------------
% A partir de aquí puedes empezar a definir tu modelo
% ------------------------------------------------

