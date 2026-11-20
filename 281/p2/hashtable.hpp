#include "hash_prime.hpp"

#include <exception>
#include <functional>
#include <vector>
#include <forward_list>

/**
 * The Hashtable class
 * The time complexity of functions are based on n and k
 * n is the size of the hashtable
 * k is the length of Key
 * @tparam Key          key type
 * @tparam Value        data type
 * @tparam Hash         function object, return the hash value of a key
 * @tparam KeyEqual     function object, return whether two keys are the same
 */
template<
        typename Key, typename Value,
        typename Hash = std::hash<Key>,
        typename KeyEqual = std::equal_to<Key>
>
class HashTable {
public:
    typedef std::pair<const Key, Value> HashNode;
    typedef std::forward_list<HashNode> HashNodeList;
    typedef std::vector<HashNodeList> HashTableData;

    /**
     * A single directional iterator for the hashtable
     * ! DO NOT NEED TO MODIFY THIS !
     */
    class Iterator {
    private:
        typedef typename HashTableData::iterator VectorIterator;
        typedef typename HashNodeList::iterator ListIterator;

        const HashTable *hashTable;
        VectorIterator bucketIt;    // an iterator of the buckets
        ListIterator listItBefore;  // a before iterator of the list, here we use "before" for quick erase and insert
        bool endFlag = false;       // whether it is an end iterator

        /**
         * Increment the iterator
         * Time complexity: Amortized O(1)
         */
        void increment() {
            if (bucketIt == hashTable->buckets.end()) {
                endFlag = true;
                return;
            }
            auto newListItBefore = listItBefore;
            ++newListItBefore;
            if (newListItBefore != bucketIt->end()) {
                if (++newListItBefore != bucketIt->end()) {
                    // use the next element in the current forward_list
                    ++listItBefore;
                    return;
                }
            }
            while (++bucketIt != hashTable->buckets.end()) {
                if (!bucketIt->empty()) {
                    // use the first element in a new forward_list
                    listItBefore = bucketIt->before_begin();
                    return;
                }
            }
            endFlag = true;
        }

        explicit Iterator(HashTable *hashTable) : hashTable(hashTable) {
            bucketIt = hashTable->buckets.begin();
            listItBefore = bucketIt->before_begin();
            endFlag = bucketIt == hashTable->buckets.end();
        }

        Iterator(HashTable *hashTable, VectorIterator vectorIt, ListIterator listItBefore) :
                hashTable(hashTable), bucketIt(vectorIt), listItBefore(listItBefore) {
            endFlag = bucketIt == hashTable->buckets.end();
        }

    public:
        friend class HashTable;

        Iterator() = delete;

        Iterator(const Iterator &) = default;

        Iterator &operator=(const Iterator &) = default;

        Iterator &operator++() {
            increment();
            return *this;
        }

        Iterator operator++(int) {
            Iterator temp = *this;
            increment();
            return temp;
        }

        bool operator==(const Iterator &that) const {
            if (endFlag && that.endFlag) return true;
            if (bucketIt != that.bucketIt) return false;
            return listItBefore == that.listItBefore;
        }

        bool operator!=(const Iterator &that) const {
            if (endFlag && that.endFlag) return false;
            if (bucketIt != that.bucketIt) return true;
            return listItBefore != that.listItBefore;
        }

        HashNode *operator->() {
            auto listIt = listItBefore;
            ++listIt;
            return &(*listIt);
        }

        HashNode &operator*() {
            auto listIt = listItBefore;
            ++listIt;
            return *listIt;
        }
    };

protected:                                                                  // DO NOT USE private HERE!
    static constexpr double DEFAULT_LOAD_FACTOR = 0.5;                      // default maximum load factor is 0.5
    static constexpr size_t DEFAULT_BUCKET_SIZE = HashPrime::g_a_sizes[0];  // default number of buckets is 5

    HashTableData buckets;                                                  // buckets, of singly linked lists
    typename HashTableData::iterator firstBucketIt;                         // help get begin iterator in O(1) time

    size_t tableSize;                                                       // number of elements
    double maxLoadFactor;                                                   // maximum load factor
    Hash hash;                                                              // hash function instance
    KeyEqual keyEqual;                                                      // key equal function instance

    /**
     * Time Complexity: O(k)
     * @param key
     * @param bucketSize
     * @return the hash value of key with a new bucket size
     */
    inline size_t hashKey(const Key &key, size_t bucketSize) const {
        return hash(key) % bucketSize;
    }

    /**
     * Time Complexity: O(k)
     * @param key
     * @return the hash value of key with current bucket size
     */
    inline size_t hashKey(const Key &key) const {
        return hash(key) % buckets.size();
    }

    /**
     * Find the minimum bucket size for the hashtable
     * The minimum bucket size must satisfy all of the following requirements:
     * - It is not less than (i.e. greater or equal to) the parameter bucketSize
     * - It is greater than floor(tableSize / maxLoadFactor)
     * - It is a (prime) number defined in HashPrime (hash_prime.hpp)
     * - It is minimum if satisfying all other requirements
     * Time Complexity: O(1)
     * @throw std::range_error if no such bucket size can be found
     * @param bucketSize lower bound of the new number of buckets
     */
    size_t findMinimumBucketSize(size_t bucketSize) const {
        // TODO: implement this function
            if (maxLoadFactor <= 0) throw std::range_error("invalid maxLoadFactor");
        // compute minimal required value: must be >= bucketSize and strictly greater than floor(tableSize/maxLoadFactor)
        size_t minByLoad = static_cast<size_t>(std::floor((double)tableSize / maxLoadFactor)) + 1;
        size_t required = std::max(bucketSize, minByLoad);

        const std::size_t* begin = &HashPrime::g_a_sizes[0];
        const std::size_t* end = begin + HashPrime::num_distinct_sizes;
        const std::size_t* it = std::lower_bound(begin, end, required);
        if (it == end) {
            throw std::range_error("no valid bucket size found");
        }
        return *it;
    }

    // TODO: define your helper functions here if necessary


public:
    HashTable() :
            buckets(DEFAULT_BUCKET_SIZE), tableSize(0), maxLoadFactor(DEFAULT_LOAD_FACTOR),
            hash(Hash()), keyEqual(KeyEqual()) {
        firstBucketIt = buckets.end();
    }

    explicit HashTable(size_t bucketSize) :
            tableSize(0), maxLoadFactor(DEFAULT_LOAD_FACTOR),
            hash(Hash()), keyEqual(KeyEqual()) {
        bucketSize = findMinimumBucketSize(bucketSize);
        buckets.resize(bucketSize);
        firstBucketIt = buckets.end();
    }

    HashTable(const HashTable &that):
        buckets(that.buckets),
        tableSize(that.tableSize),
        maxLoadFactor(that.maxLoadFactor),
        hash(that.hash),
        keyEqual(that.keyEqual){
        // TODO: implement this function
            // set firstBucketIt to first non-empty bucket in the new buckets
            firstBucketIt = buckets.end();
            for (auto it = buckets.begin(); it != buckets.end(); ++it) {
                if (!it->empty()) {
                    firstBucketIt = it;
                    break;
                }
            }
        }

    HashTable &operator=(const HashTable &that) {
        // TODO: implement this function
        if (this == &that) return *this;
        HashTable tmp(that); // use copy ctor
        // swap members
        buckets.swap(tmp.buckets);
        std::swap(firstBucketIt, tmp.firstBucketIt);
        std::swap(tableSize, tmp.tableSize);
        std::swap(maxLoadFactor, tmp.maxLoadFactor);
        std::swap(hash, tmp.hash);
        std::swap(keyEqual, tmp.keyEqual);
        return *this;
    };

    ~HashTable() = default;

    Iterator begin() {
        if (firstBucketIt != buckets.end()) {
            return Iterator(this, firstBucketIt, firstBucketIt->before_begin());
        }
        return end();
    }

    Iterator end() {
        return Iterator(this, buckets.end(), buckets.begin()->before_begin());
    }

    /**
     * Find whether the key exists in the hashtable
     * Time Complexity: Amortized O(k)
     * @param key
     * @return whether the key exists in the hashtable
     */
    bool contains(const Key &key) {
        return find(key) != end();
    }

    /**
     * Find the value in hashtable by key
     * If the key exists, iterator points to the corresponding value, and it.endFlag = false
     * Otherwise, iterator points to the place that the key were to be inserted, and it.endFlag = true
     * Time Complexity: Amortized O(k)
     * @param key
     * @return a pair (success, iterator of the value)
     */
    Iterator find(const Key &key) {
        // TODO: implement this function
        if (buckets.empty()) return end();
        size_t idx = hashKey(key);
        auto bucketIt = buckets.begin() + static_cast<typename HashTableData::difference_type>(idx);
        auto prev = bucketIt->before_begin();
        for (auto it = bucketIt->begin(); it != bucketIt->end(); ++it) {
            if (keyEqual(it->first, key)) {
                // prev is before the found element
                return Iterator(this, bucketIt, prev);
            }
            ++prev;
        }
        // not found -> return end iterator (per spec for not found iterator should have endFlag = true)
        return end();
    }

    /**
     * Insert value into the hashtable according to an iterator returned by find
     * the function can be only be called if no other write actions are done to the hashtable after the find
     * If the key already exists, overwrite its value
     * firstBucketIt should be updated
     * If load factor exceeds maximum value, rehash the hashtable
     * Time Complexity: O(k)
     * @param it an iterator returned by find
     * @param key
     * @param value
     * @return whether insertion took place (return false if the key already exists)
     */
    bool insert(const Iterator &it, const Key &key, const Value &value) {
        // TODO: implement this function
        // 如果提供的 iterator 指向有效元素，且该元素就是要插入的 key，则覆盖并返回 false
        if (!it.endFlag) {
            // it.listItBefore 指向要插入元素的前驱
            auto before = it.listItBefore;
            auto candidate = before;
            ++candidate; // candidate 指向实际元素
            if (candidate != it.bucketIt->end() && keyEqual(candidate->first, key)) {
                // 覆盖 value
                const_cast<Value&>(candidate->second) = value;
                return false;
            }
        }

        // 否则按 key 的 hash 找到桶并插入
        size_t idx = hashKey(key);
        auto bucketIt = buckets.begin() + static_cast<typename HashTableData::difference_type>(idx);

        // 再次确认桶中是否存在（避免 race-style 的重复插入；尽管上面检查了 it）
        for (auto &node : *bucketIt) {
            if (keyEqual(node.first, key)) {
                node.second = value;
                return false;
            }
        }

        bucketIt->push_front(HashNode(key, value));
        ++tableSize;

        if (firstBucketIt == buckets.end() || bucketIt < firstBucketIt) {
            firstBucketIt = bucketIt;
        }

        if (loadFactor() > maxLoadFactor) {
            size_t hint = buckets.empty() ? 1 : buckets.size() * 2;
            rehash(hint);
        }

        return true;
    }

    /**
     * Insert <key, value> into the hashtable
     * If the key already exists, overwrite its value
     * firstBucketIt should be updated
     * If load factor exceeds maximum value, rehash the hashtable
     * Time Complexity: Amortized O(k)
     * @param key
     * @param value
     * @return whether insertion took place (return false if the key already exists)
     */
    bool insert(const Key &key, const Value &value) {
        // TODO: implement this function
        // 找到目标桶
        size_t idx = hashKey(key);
        auto bucketIt = buckets.begin() + static_cast<typename HashTableData::difference_type>(idx);

        // 如果 key 已存在：覆盖并返回 false
        for (auto &node : *bucketIt) {
            if (keyEqual(node.first, key)) {
                node.second = value;
                return false;
            }
        }

        // 不存在 -> 插入到桶头
        bucketIt->push_front(HashNode(key, value));
        ++tableSize;

        // 更新 firstBucketIt（若表原为空或新桶索引更靠前）
        if (firstBucketIt == buckets.end() || bucketIt < firstBucketIt) {
            firstBucketIt = bucketIt;
        }

        // 载荷因子超限 -> 提供 hint 给 rehash（rehash 内部负责调用 findMinimumBucketSize）
        if (loadFactor() > maxLoadFactor) {
            size_t hint = buckets.empty() ? 1 : buckets.size() * 2;
            rehash(hint);
        }

        return true;
    }

    /**
     * Erase the key if it exists in the hashtable, otherwise, do nothing
     * DO NOT rehash in this function
     * firstBucketIt should be updated
     * Time Complexity: Amortized O(k)
     * @param key
     * @return whether the key exists
     */
    bool erase(const Key &key) {
        // TODO: implement this function
        if (buckets.empty()) return false;
        size_t idx = hashKey(key);
        auto bucketIt = buckets.begin() + static_cast<typename HashTableData::difference_type>(idx);
        auto prev = bucketIt->before_begin();
        for (auto cur = bucketIt->begin(); cur != bucketIt->end(); ++cur) {
            if (keyEqual(cur->first, key)) {
                bucketIt->erase_after(prev); // erase the element after prev
                --tableSize;
                // update firstBucketIt if needed
                if (bucketIt->empty()) {
                    // if erased was the firstBucketIt, find next non-empty
                    if (firstBucketIt == bucketIt) {
                        firstBucketIt = buckets.end();
                        for (auto it = buckets.begin(); it != buckets.end(); ++it) {
                            if (!it->empty()) { firstBucketIt = it; break; }
                        }
                    }
                }
                if (tableSize == 0) firstBucketIt = buckets.end();
                return true;
            }
            ++prev;
        }
        return false;
    }

    /**
     * Erase the key at the input iterator
     * If the input iterator is the end iterator, do nothing and return the input iterator directly
     * firstBucketIt should be updated
     * Time Complexity: O(1)
     * @param it
     * @return the iterator after the input iterator before the erase
     */
    Iterator erase(const Iterator &it) {
        // TODO: implement this function
        if (it.endFlag) return it; // do nothing if end
        auto bucketIt = it.bucketIt;
        auto before = it.listItBefore;
        // compute iterator to node after the one to be erased
        auto afterIt = before;
        ++afterIt; // this is the element to erase
        ++afterIt; // this is the element after the one to erase

        // perform erase (erase_after on 'before')
        bucketIt->erase_after(before);
        --tableSize;

        // if there is an element after the erased one in the same bucket,
        // we should return Iterator(this, bucketIt, before) (since next element is after 'before')
        if (before != bucketIt->end()) {
            auto next = before;
            ++next;
            if (next != bucketIt->end()) {
                return Iterator(this, bucketIt, before);
            }
        }

        // otherwise, need to find next non-empty bucket
        auto nextBucket = bucketIt;
        ++nextBucket;
        while (nextBucket != buckets.end() && nextBucket->empty()) ++nextBucket;
        if (nextBucket != buckets.end()) {
            return Iterator(this, nextBucket, nextBucket->before_begin());
        }

        // no next element -> end()
        if (tableSize == 0) firstBucketIt = buckets.end();
        if (firstBucketIt == bucketIt && bucketIt->empty()) {
            // recompute firstBucketIt
            firstBucketIt = buckets.end();
            for (auto it2 = buckets.begin(); it2 != buckets.end(); ++it2) {
                if (!it2->empty()) { firstBucketIt = it2; break; }
            }
        }
        return end();
    }

    /**
     * Get the reference of value by key in the hashtable
     * If the key doesn't exist, create it first (use default constructor of Value)
     * firstBucketIt should be updated
     * If load factor exceeds maximum value, rehash the hashtable
     * Time Complexity: Amortized O(k)
     * @param key
     * @return reference of value
     */
    Value &operator[](const Key &key) {
        // TODO: implement this function
        size_t idx = hashKey(key);
        auto bucketIt = buckets.begin() + static_cast<typename HashTableData::difference_type>(idx);

        // 如果存在，直接返回引用
        for (auto it = bucketIt->begin(); it != bucketIt->end(); ++it) {
            if (keyEqual(it->first, key)) {
                return it->second;
            }
        }

        // 不存在 -> 插入默认构造的 Value
        bucketIt->push_front(HashNode(key, Value()));
        ++tableSize;

        // 更新 firstBucketIt
        if (firstBucketIt == buckets.end() || bucketIt < firstBucketIt) {
            firstBucketIt = bucketIt;
        }

        // 如果插入导致需要 rehash，传入 hint（不在此处调用 findMinimumBucketSize）
        if (loadFactor() > maxLoadFactor) {
            size_t hint = buckets.empty() ? 1 : buckets.size() * 2;
            rehash(hint);

            // rehash 会使迭代器失效，必须在新 buckets 中重新查找并返回引用
            size_t newIdx = hash(key) % buckets.size();
            auto &newBucket = buckets[newIdx];
            for (auto &node : newBucket) {
                if (keyEqual(node.first, key)) return node.second;
            }
            // 正常情况下不会到这儿，抛异常以便调试（说明 rehash 有问题）
            throw std::logic_error("operator[]: inserted element not found after rehash");
        }

        // 未触发 rehash，新元素一定在该桶的 front()
        return bucketIt->front().second;
    }

    /**
     * Rehash the hashtable according to the (hinted) number of buckets
     * The bucket size after rehash need not be same as the parameter bucketSize
     * Instead, findMinimumBucketSize is called to get the correct number
     * firstBucketIt should be updated
     * Do nothing if the bucketSize doesn't change
     * Time Complexity: O(nk)
     * @param bucketSize lower bound of the new number of buckets
     */
    void rehash(size_t bucketSize) {
        //bucketSize = findMinimumBucketSize(bucketSize);
        //if (bucketSize == buckets.size()) return;
        // TODO: implement this function
        HashTableData newBuckets;
        newBuckets.resize(bucketSize);

        // move elements to new buckets
        for (auto &oldBucket : buckets) {
            for (auto &node : oldBucket) {
                size_t newIdx = hash(node.first) % bucketSize; // use hash directly with new bucket size
                newBuckets[newIdx].push_front(node); // push_front is fine (order in bucket doesn't matter)
            }
        }

        // swap into place
        buckets.swap(newBuckets);

        // recompute firstBucketIt
        firstBucketIt = buckets.end();
        for (auto it = buckets.begin(); it != buckets.end(); ++it) {
            if (!it->empty()) {
                firstBucketIt = it;
                break;
            }
        }
        // tableSize remains the same
    }

    /**
     * @return the number of elements in the hashtable
     */
    size_t size() const { return tableSize; }

    /**
     * @return the number of buckets in the hashtable
     */
    size_t bucketSize() const { return buckets.size(); }

    /**
     * @return the current load factor of the hashtable
     */
    double loadFactor() const { return (double) tableSize / (double) buckets.size(); }

    /**
     * @return the maximum load factor of the hashtable
     */
    double getMaxLoadFactor() const { return maxLoadFactor; }

    /**
     * Set the max load factor
     * @throw std::range_error if the load factor is too small
     * @param loadFactor
     */
    void setMaxLoadFactor(double loadFactor) {
        if (loadFactor <= 1e-9) {
            throw std::range_error("invalid load factor!");
        }
        maxLoadFactor = loadFactor;
        rehash(buckets.size());
    }

};

