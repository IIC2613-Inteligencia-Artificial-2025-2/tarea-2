% ESTE TEST DEBE DAR INSATISFACIBLE POR LA LIMITACIÓN DE INVENTARIO

#const maxz = 0.
ancho(4). alto(4).

% objetivo: mismo objetivo 2x2 que el caso 01
objetivo(1,1,amarillo). objetivo(2,1,amarillo).
objetivo(1,2,amarillo). objetivo(2,2,amarillo).

% inventario:
cupo(lineal2h, 1). 
cupo(lineal2v, 1).
cupo(lineal3h, 0). 
cupo(lineal3v, 0).
cupo(lineal4h, 0).  
cupo(lineal4v, 0).
cupo(cuadrado2x2, 0).
cupo(l2x3norte1, 0). 
cupo(l2x3norte2, 0). 
cupo(l2x3este1, 0). 
cupo(l2x3este2, 0). 
cupo(l2x3sur1, 0). 
cupo(l2x3sur2, 0). 
cupo(l2x3oeste1, 0). 
cupo(l2x3oeste2, 0). 