#include "ProgramacionDinamica.h"
#include <algorithm>
#include <iostream>
#include <limits>


using namespace std;


//Funcion para el bottom-up iterativo
std::vector<int> reconstruir_solucion(const std::vector<std::vector<double>>& pd) {

    int n = pd.size();
    int m = pd[0].size();
    
    //Busco minimo ultima fila
    int j_actual = 0;

    for (int j=1;j<m;j++) {
        
        if(pd[n-1][j] < pd[n-1][j_actual]) j_actual = j;

    }

    //Reconstruyo solucion
    vector<int> res(n); //Vector solucion optima
    res[n-1] = j_actual; //Indexado desde 0
    
    int i_actual = n-1; //Ultima fila

    while (i_actual > 0) {
        double izq; double der;
        if (j_actual==0) izq = std::numeric_limits<double>::infinity(); else izq = pd[i_actual - 1][j_actual - 1]; //Caso borde (No existe padre izq)
        double medio = pd[i_actual - 1][j_actual];
        if(j_actual== m-1) der = std::numeric_limits<double>::infinity(); else der = pd[i_actual - 1][j_actual + 1]; //Caso borde (No existe padre der)

        double minimo = min(izq,min(medio,der)); // Nos quedamos con el camino mas chico
        
        if(minimo == izq) {j_actual = j_actual - 1;}
        else if (minimo == der) j_actual = j_actual + 1;

        res[i_actual - 1] = j_actual; //Indexado desde 0
        i_actual--;
    }
    
    
    return res;
}



std::vector<int> encontrar_camino_pd(const std::vector<std::vector<double>>& energia, std::vector<std::vector<double>>& pd) {

    int n = energia.size();
    int m = energia[0].size();

    //Rellenamos la primera fila
    for (int j=0;j<m;j++) {
        pd[0][j] = energia[0][j];
    }

    //Rellenamos la matriz
    for (int i=1; i<n;i++) {

        //Borde izquierdo (Solo con el padre del medio y der)
        pd[i][0] = min(pd[i-1][0],pd[i-1][1]) + energia[i][0];

        //Casos del medio
        for (int j=1;j<m-1;j++) {

            //Nos fijamos en los tres posibles padres
            double izq = pd[i-1][j-1];
            double medio = pd[i-1][j];
            double der = pd[i-1][j+1];
        
            pd[i][j] = min(min(izq,medio),der) + energia[i][j];
        }

        //Borde derecho (Solo con el padre del medio e izq)
        pd[i][m-1] = min(pd[i-1][m-1],pd[i-1][m-2]) + energia[i][m-1];
    }

    
    return reconstruir_solucion(pd);
   
}


std::vector<int> encontrarSeamPD(const std::vector<std::vector<double>>& energia) {
    int n = energia.size();
    if(n==0) return {}; //Matriz vacia
    int m = energia[0].size();
    if(m==0) return {}; //Matrz con 0 columnas

    if(m==1) { //Caso unica columna
        return vector<int>(n,1);
    }
    
    std::vector<std::vector<double>> pd(n, std::vector<double>(m)); //Memo
    vector<int> res = encontrar_camino_pd(energia, pd);
    

    return res;
}
