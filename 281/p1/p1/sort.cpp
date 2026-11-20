#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
#include <fstream>

#include "sort.hpp"

struct Comparison{
    bool operator()(int a, int b) {
        return a < b;
    }
};

int main() {
    std::vector<int> vec1(1000);
    std::generate(vec1.begin(), vec1.end(), []() { return rand() % 1000; });
    std::for_each(vec1.begin(), vec1.end(), [](int& num) { num -= 500; });
    std::vector<int> vec = {-3, -1, -2, 0, 2, 1, 2,2,2};
    quick_sort_inplace(vec1, Comparison());
    quick_sort_inplace(vec, Comparison());
    std::ofstream outfile("output.txt"); // 输出文件名为 output.txt
    if (!outfile) {
        std::cerr << "无法打开文件进行写入！" << std::endl;
        return 1;
    }
    for (int num : vec1) {
        outfile << num << std::endl;
    }
    outfile.close();
    return 0;
}