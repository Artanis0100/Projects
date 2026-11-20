#ifndef VE281P1_SORT_HPP
#define VE281P1_SORT_HPP

#include <vector>
#include <stdlib.h>
#include <functional>

template<typename T, typename Compare>
void submerge_sort(std::vector<T> &vector, Compare comp = std::less<T>(), int left = 0, int right = -1);

template<typename T, typename Compare>
void quick_sort_extra_helper(std::vector<T> &vector, Compare comp = std::less<T>(), int left = 0, int right = -1);

template<typename T, typename Compare>
void quick_sort_helper(std::vector<T> &vector, Compare comp = std::less<T>(), int left = 0, int right = -1);

template<typename T, typename Compare>
int partition_extra(std::vector<T> &vector, Compare comp = std::less<T>(), int left = 0, int right = -1);

template<typename T, typename Compare>
int partition(std::vector<T> &vector, Compare comp = std::less<T>(), int left = 0, int right = -1);

template<typename T, typename Compare>
void bubble_sort(std::vector<T> &vector, Compare comp = std::less<T>()) {
    for (int i = static_cast<int>(vector.size()) - 2; i >= 0; i--) {
        bool swapped = false;
        for (int j = 0; j <= i; j++) {
            if (comp(vector[j + 1], vector[j])) {
                std::swap(vector[j], vector[j + 1]);
                swapped = true;
            }
        }
        if (!swapped) {
            break;
        }
    }
    // TODO: implement
}

template<typename T, typename Compare>
void insertion_sort(std::vector<T> &vector, Compare comp = std::less<T>()) {
    for (int i = 1; i < static_cast<int>(vector.size()); i++) {
        T key = vector[i];
        int j = i - 1;
        while (j >= 0 && comp(key, vector[j])) {
            vector[j + 1] = vector[j];
            j--;
        }
        vector[j + 1] = key;
    }
    // TODO: implement
}

template<typename T, typename Compare>
void selection_sort(std::vector<T> &vector, Compare comp = std::less<T>()) {
    for (int i = 0; i < static_cast<int>(vector.size()) - 1; i++) {
        int minIndex = i;
        for (int j = i + 1; j < static_cast<int>(vector.size()); j++) {
            if (comp(vector[j], vector[minIndex])) {
                minIndex = j;
            }
        }
        std::swap(vector[i], vector[minIndex]);
    }
    // TODO: implement
}

template<typename T, typename Compare>
void merge_sort(std::vector<T> &vector, Compare comp = std::less<T>()) {
    int left = 0;
    int right = static_cast<int>(vector.size()) - 1;
    submerge_sort(vector, comp, left, right);
    // TODO: implement
}

template<typename T, typename Compare>
void submerge_sort(std::vector<T> &vector, Compare comp, int left, int right){
    if (left >= right) return;
    int mid = left + (right - left) / 2;
    submerge_sort(vector, comp, left, mid);
    submerge_sort(vector, comp, mid + 1, right);
    std::vector<T> tempt(right - left + 1);
    int i = left, j = mid + 1, k = 0;
    while (i <= mid && j <= right) {
        if (comp(vector[i], vector[j])) {
            tempt[k++] = vector[i++];
        } else {
            tempt[k++] = vector[j++];
        }
    }
    while (i <= mid) {
        tempt[k++] = vector[i++];
    }
    while (j <= right) {
        tempt[k++] = vector[j++];
    }
    for (int p = 0; p < static_cast<int>(tempt.size()); p++) {
        vector[left + p] = tempt[p];
    }
}

template<typename T, typename Compare>
void quick_sort_extra(std::vector<T> &vector, Compare comp = std::less<T>()) {
    int left = 0;
    int right = static_cast<int>(vector.size()) - 1;
    quick_sort_extra_helper(vector, comp, left, right);
    // TODO: implement
}

template<typename T, typename Compare>
void quick_sort_inplace(std::vector<T> &vector, Compare comp = std::less<T>()) {
    int left = 0;
    int right = static_cast<int>(vector.size()) - 1;
    quick_sort_helper(vector, comp, left, right);
    // TODO: implement
}

template<typename T, typename Compare>
void quick_sort_extra_helper(std::vector<T> &vector, Compare comp, int left, int right) {
    if (left >= right) return;
    int pivotIndex = partition_extra(vector, comp, left, right);
    quick_sort_extra_helper(vector, comp, left, pivotIndex - 1);
    quick_sort_extra_helper(vector, comp, pivotIndex + 1, right);
}

template<typename T, typename Compare>
void quick_sort_helper(std::vector<T> &vector, Compare comp, int left, int right) {
    if (left >= right) return;
    int pivotIndex = partition(vector, comp, left, right);
    quick_sort_helper(vector, comp, left, pivotIndex - 1);
    quick_sort_helper(vector, comp, pivotIndex + 1, right);
}

template<typename T, typename Compare>
int partition_extra(std::vector<T> &vector, Compare comp, int left, int right){
    int random_number = left + rand() % (right - left + 1);
    std::swap(vector[left], vector[random_number]);
    T pivot = vector[left];
    std::vector<T> tempt(right - left + 1);
    int j = left; int k = right;
    for (int i = left + 1; i <= right; i++) {
        if (comp(vector[i], pivot)) {
            tempt[j - left] = vector[i];
            j++;
        } else {
            tempt[k - left] = vector[i];
            k--;
        }
    }
    for (int i = left; i < j; i++) {
        vector[i] = tempt[i - left];
    }
    vector[j] = pivot;
    for (int i = k + 1; i <= right; i++) {
        vector[i] = tempt[i - left];
    }
    return j;
}

template<typename T, typename Compare>
int partition(std::vector<T> &vector, Compare comp, int left, int right){
    int random_number = left + rand() % (right - left + 1);
    std::swap(vector[left], vector[random_number]);
    T pivot = vector[left];
    int i = left + 1;
    int j = right;
    while (true) {
        while (i <= right && comp(vector[i], pivot)) i++;
        while (j >= left + 1 && comp(pivot, vector[j])) j--;
        if (i >= j) break;
        std::swap(vector[i], vector[j]);
        i++;
        j--;
    }
    if (j == left + 1 && j == i) return j - 1;
    else {
        std::swap(vector[left], vector[j]);
        return j;
    }
}

#endif //VE281P1_SORT_HPP