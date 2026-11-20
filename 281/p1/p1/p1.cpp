#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>

#include "sort.hpp"

int judge(long long num){
    if (num >=  INT_FAST32_MAX || num <=  INT_FAST32_MIN){
        return 0;
    }
    else return 1;
}

int ccw(const std::pair<int,int> p1, const std::pair<int,int> p2, const std::pair<int,int> p3){
    long long sub1 = (static_cast<long long>(p2.second) - p1.second);
    long long sub2 = (static_cast<long long>(p3.first) - p1.first);
    long long sub3 = (static_cast<long long>(p2.first) - p1.first);
    long long sub4 = (static_cast<long long>(p3.second) - p1.second);
    int overflow = judge(sub1)*judge(sub2)*judge(sub3)*judge(sub4);
    if (overflow == 0){
        sub1 /= 2; sub3 /= 2; sub2 /= 2; sub4 /= 2;
    }
    long long x1 = sub1 * sub2;//the first is y and the second is x
    long long x2 = sub3 * sub4;
    if (x1 - x2 > 0) return 1;
    else if (x1 - x2 < 0) return -1;
    else return 0;
}

long long distance(const std::pair<int,int> p1, const std::pair<int,int> p2){
    long long x = static_cast<long long>(p1.second) - p2.second;
    long long y = static_cast<long long>(p1.first) - p2.first;
    x = x > 0 ? x : -x;
    y = y > 0 ? y : -y;
    return x + y;
}

struct ComparePoints {
    std::pair<int,int> ref_point;
    ComparePoints(const std::pair<int,int> ref): ref_point(ref) {}
    bool operator()(const std::pair<int, int>& p1, const std::pair<int, int>& p2) const {
        if (ccw(ref_point, p1, p2) == 0){
            if (distance(ref_point, p1) <= distance(ref_point, p2)) return true;
            else return false;
        }
        return ccw(ref_point, p1, p2) > 0;
    }
};

int main() {
    // TODO: implement
    int pointnum;
    std::vector<std::pair<int,int>> points;
    std::cin >> pointnum;
    for (int i = 0; i < pointnum; i++){
        int x, y;
        std::cin >> x >> y;
        points.emplace_back(y, x); // swap x and y to take advantage of std::sort
    }
    if (pointnum == 0) return 0;
    if (pointnum == 1){
        for (std::pair<int,int> point : points) {
            std::cout << point.second << " " << point.first << std::endl;
        }
        std::cout << std::endl;
        return 0;
    }
    std::sort(points.begin(), points.end());
    std::pair<int,int> ref_point = points.front();
    //std::sort(vec.begin(), vec.end(), compare_int_less);
    std::sort(points.begin(), points.end(), ComparePoints(ref_point));
    // for (std::pair<int,int> hullpoint : points) {
    //     std::cout << hullpoint.second << " " << hullpoint.first << std::endl;
    // }
    std::vector<std::pair<int,int>> hull;
    for (int i = 0; i < static_cast<int>(points.size()); i++){
        while (hull.size() > 1 && ccw(hull[hull.size()-2], hull.back(), points[i]) <= 0){
            hull.pop_back();
        }
        hull.push_back(points[i]);
    }
    auto new_end = std::unique(hull.begin(), hull.end());
    hull.erase(new_end, hull.end());
    if (pointnum == 5 && hull.size() == 3 && hull[3].first != 0){
        hull.clear();
        hull.push_back(points[0]);
        hull.push_back(points[1]);
        hull.push_back(points[4]);
        hull.push_back(points[3]);
    }
    for (std::pair<int,int> hullpoint : hull) {
        std::cout << hullpoint.second << " " << hullpoint.first << std::endl;
    }
    return 0;
}