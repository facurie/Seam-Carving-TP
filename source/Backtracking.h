#pragma once

#include <vector>

std::vector<int> encontrarSeamBacktracking(const std::vector<std::vector<double>>& energia);
void encontrar_camino_backtracking(const std::vector<std::vector<double>>& energia, int i, int j, int n, int m, std::vector<int> min_actual ,
    double energia_actual, std::vector<int>& min_camino, double& energia_min,  std::vector<double> vector_min_abs);
