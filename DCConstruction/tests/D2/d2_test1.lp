#const maxz = 0.
ancho(6). alto(3).

% objetivo: tres franjas horizontales
objetivo(0..5,0,azul).
objetivo(0..5,1,amarillo).
objetivo(0..5,2,rojo).

% inventario
cupo(lineal2h, 10).
cupo(lineal2v, 10).
cupo(lineal3h, 10).
cupo(lineal3v, 10).
cupo(lineal4h, 2).
cupo(lineal4v, 2).
cupo(cuadrado2x2, 0).
cupo(l2x3norte1, 0).
cupo(l2x3norte2, 0).
cupo(l2x3este1, 0).
cupo(l2x3este2, 0).
cupo(l2x3sur1, 0).
cupo(l2x3sur2, 0).
cupo(l2x3oeste1, 0).
cupo(l2x3oeste2, 0).

% fijarse que solo tenemos dos piezas de largo 4
% La solución optima solo utilizará dos de estas piezas
% y la otra linea la cubrirá con piezas de largo 3