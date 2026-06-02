#include "FuerzaBruta.h"
#include <iostream>
#include <limits>

using namespace std;
void encontrar_camino(const std::vector<std::vector<double>>& energia, int i, int j, int n, int m, vector<int> min_actual ,
    double energia_actual, vector<int>& min_camino, double& energia_min) {

    if(i < 0 || j < 0 || i >= n || j >= m) { //Caso base (Se pasa de la matriz)
        return;
    }

    min_actual[i] = j; //Indexando desde 0
    energia_actual += energia[i][j]; //Sumo la energia

    if (i==n-1) { //LLegue hasta el final

        if(energia_actual < energia_min) { //Verifico si hay nuevo minimo y actualizo el minimo
            energia_min = energia_actual; 
            min_camino = min_actual;
        }
        return;
    }

    encontrar_camino(energia, i+1, j-1, n, m, min_actual, energia_actual, min_camino, energia_min); //Abajo izq
    encontrar_camino(energia, i+1, j, n, m, min_actual, energia_actual, min_camino, energia_min); //Abajo 
    encontrar_camino(energia, i+1, j+1, n, m, min_actual, energia_actual, min_camino, energia_min); //Abajo der
    

}



std::vector<int> encontrarSeamFuerzaBruta(const std::vector<std::vector<double>>& energia) {
     
    int n = energia.size();
    if(n==0) return {}; //Caso matriz vacia

    int m = energia[0].size();
    if(m==0) return {}; //Caso matriz con 0 columnas

    std::vector<int> min_camino;
    std::vector<int> min_actual(n); 
    double energia_min = std::numeric_limits<double>::infinity(); //Inicializamos energia minima en infinito (No la tenemos todavia)

    for (int j = 0; j<m; j++) { //Para cada nodo de la primera fila hago Seam Carving
        encontrar_camino(energia,0,j,n,m,min_actual,0, min_camino, energia_min);
    }

    return min_camino;
}




