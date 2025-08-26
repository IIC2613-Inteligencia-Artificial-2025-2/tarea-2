% ESTE PROBLEMA DEBE DAR INSATISFACIBLE PORQUE 
% NO TODAS LAS PIEZAS ESTAN CONECTADAS ENTRE SÍ.

#const maxz = 0.
ancho(10). alto(10).

% objetivo: un marco con un cuadrado interior
% Marco 6x6 con hoyo 2x2 en el centro
objetivo(2,2..7,azul).
objetivo(7,2..7,azul).
objetivo(3..7,2,azul).
objetivo(3..7,7,azul).

% Cuadrado interior 2x2 amarillo
objetivo(4,4,amarillo).
objetivo(4,5,amarillo).
objetivo(5,4,amarillo).
objetivo(5,5,amarillo).

% Inventario
cupo(lineal2h, 20).
cupo(lineal2v, 20).
cupo(lineal3h, 20).
cupo(lineal3v, 20).
cupo(lineal4h, 10).
cupo(lineal4v, 10).
cupo(cuadrado2x2, 10).
cupo(l2x3norte1, 10).
cupo(l2x3norte2, 10).
cupo(l2x3este1, 10).
cupo(l2x3este2, 10).
cupo(l2x3sur1, 10).
cupo(l2x3sur2, 10).
cupo(l2x3oeste1, 10).
cupo(l2x3oeste2, 10).
