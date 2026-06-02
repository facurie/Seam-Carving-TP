#include "Backtracking.h"
#include <limits>
#include <iostream>

using namespace std;

vector<double> vector_minimo(const vector<vector<double>> matriz){
    //Funcion auxiliar
    //Busca el minimo de cada fila y lo insertamos en un vector
    vector<double>res ={};
    for (int i = 0; i < matriz.size(); i++){
        double min = matriz[i][0];
        for (int j = 0; j < matriz[0].size(); j++){
            if (min > matriz[i][j]) {
                min = matriz[i][j];
            }
        }
        res.push_back(min);
    }
    return res;


}
double suma_desde_i(vector<double> v, int i){

    //Funcion auxiliar para la poda. Suma un vector desde la posicion i hasta el final
    double res = 0;
    for (int j = i; j <v.size();j++){
        res+=v[j];
    }
    return res;
}




void encontrar_camino_backtracking(const std::vector<std::vector<double>>& energia, int i, int j, int n, int m, std::vector<int> min_actual ,
    double energia_actual, std::vector<int>& min_camino, double& energia_min,  std::vector<double> vector_min_abs) {

    if(i < 0 || j < 0 || i >= n || j >= m) { //Caso base (Se pasa de la matriz)
        return;
    }

    min_actual[i] = j; //Indexamos desde 0
    energia_actual += energia[i][j]; //Sumo la energia

    //Poda de optimalidad
    if(energia_actual + suma_desde_i(vector_min_abs, i+1) >= energia_min) return;
    //encuentra el vector de menor posible energia, se fija si la suma de energia actual +
    //la menor suma posible desde el i que se encuentra la recursion es mayor a la energia minima



    if (i==n-1) { //LLegue hasta el final

        if(energia_actual < energia_min) { //Verifico si hay nuevo minimo
            energia_min = energia_actual;
            min_camino = min_actual;
        }
        return;
    }

    encontrar_camino_backtracking(energia, i+1, j-1, n, m, min_actual, energia_actual, min_camino, energia_min,  vector_min_abs); //Abajo izq
    encontrar_camino_backtracking(energia, i+1, j, n, m, min_actual, energia_actual, min_camino, energia_min,  vector_min_abs); //Abajo 
    encontrar_camino_backtracking(energia, i+1, j+1, n, m, min_actual, energia_actual, min_camino, energia_min,  vector_min_abs); //Abajo der
    

}



std::vector<int> encontrarSeamBacktracking(const std::vector<std::vector<double>>& energia) {
    int n = energia.size();
    if(n==0) return {}; //Matriz vacia
    int m = energia[0].size();
    if(m==0) return {}; //Matriz con 0 columnas


    std::vector<int> min_camino;
    std::vector<int> min_actual(n);
    double energia_min = std::numeric_limits<double>::infinity(); //Inicializamos energia minima con infinito (No la tenemos todavia)
    vector<double> vector_min_abs = vector_minimo(energia);
    for (int j = 0; j<m; j++) {
        encontrar_camino_backtracking(energia,0,j,n,m,min_actual,0, min_camino, energia_min, vector_min_abs); //Para cada nodo de la primera fila hago Seam Carving
    }

    return min_camino;
}
