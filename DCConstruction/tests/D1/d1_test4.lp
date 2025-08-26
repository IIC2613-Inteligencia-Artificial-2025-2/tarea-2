#const maxz = 0.
ancho(11). alto(11).

% objetivo: Una pokéball :D
objetivo(2..8,1,amarillo). 
objetivo(2..8,9,amarillo).
objetivo(1,2..4,amarillo). objetivo(1,6..8,amarillo).
objetivo(9,2..4,amarillo). objetivo(9,6..8,amarillo).
objetivo(2..8,5,amarillo).
objetivo(4..6,4,amarillo). objetivo(4..6,6,amarillo).
objetivo(2,2,amarillo). objetivo(2,8,amarillo).
objetivo(8,2,amarillo). objetivo(8,8,amarillo).

% inventario:
cupo(lineal2h, 5). 
cupo(lineal2v, 5).
cupo(lineal3h, 5). 
cupo(lineal3v, 5).
cupo(lineal4h, 5).  
cupo(lineal4v, 5).
cupo(cuadrado2x2, 5).
cupo(l2x3norte1, 5). 
cupo(l2x3norte2, 5). 
cupo(l2x3este1, 5). 
cupo(l2x3este2, 5). 
cupo(l2x3sur1, 5). 
cupo(l2x3sur2, 5). 
cupo(l2x3oeste1, 5). 
cupo(l2x3oeste2, 5). 