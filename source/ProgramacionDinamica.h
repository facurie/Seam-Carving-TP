#pragma once

#include <vector>

std::vector<int> encontrarSeamPD(const std::vector<std::vector<double>>& energia);

std::vector<int> reconstruir_solucion(const std::vector<std::vector<double>>& pd);

std::vector<int> encontrar_camino_pd(const std::vector<std::vector<double>>& energia, std::vector<std::vector<double>>& pd);