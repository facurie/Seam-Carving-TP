#pragma once

#include <vector>

std::vector<int> encontrarSeamFuerzaBruta(const std::vector<std::vector<double>>& energia);
void encontrar_camino(const std::vector<std::vector<double>>& energia, int i, int j, int n, int m, std::vector<int> min_actual ,
    double energia_actual, std::vector<int>& min_camino, double& energia_min);
