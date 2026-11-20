#include <vector>
#include <string>
#pragma once
#include <bits/stdc++.h>
using namespace std;

/**
 * @brief  Read your map from stdin
 * @note   Input format: See project description
 * @param  &grid: You should first resize the grid! Modify it inplace.
 * @retval None
 */
// sokoban.hpp -- implement read_map and solve

void read_map(std::vector<std::string> &grid) {
    // Read dimensions first: columns then rows according to project description example
    int cols = 0, rows = 0;
    if (!(cin >> cols >> rows)) {
        grid.clear();
        return;
    }
    string line;
    getline(cin, line); // consume endline
    grid.clear();
    grid.reserve(rows);
    for (int r = 0; r < rows; ++r) {
        string row;
        // read a full line; if line shorter/padded, keep as-is
        std::getline(cin, row);
        // if the line might be empty because previous >> left newline, handle by reading again
        if ((int)row.size() == 0 && r >= 0) {
            // try again until non-empty or EOF
            std::getline(cin, row);
        }
        // If row contains spaces or is longer/shorter, we keep as read.
        // But we try to trim any trailing '\r' (in case of CRLF).
        if (!row.empty() && row.back() == '\r') row.pop_back();
        // If input lines might be shorter than cols, pad with '.'; if longer, keep as-is.
        if ((int)row.size() < cols) row += string(cols - (int)row.size(), '.');
        grid.push_back(row);
    }
}

// Helper: directions
static const int dr[4] = {-1, 0, 1, 0}; // U, R, D, L
static const int dc[4] = {0, 1, 0, -1};
static const char dch[4] = {'U', 'R', 'D', 'L'};

// Helper: encode box positions into canonical string (sorted)
static string encode_state(int pr, int pc, const vector<pair<int,int>>& boxes) {
    vector<pair<int,int>> b = boxes;
    sort(b.begin(), b.end());
    string s;
    s.reserve(32 + b.size()*8);
    s += to_string(pr);
    s.push_back(',');
    s += to_string(pc);
    for (auto &p: b) {
        s.push_back(';');
        s += to_string(p.first);
        s.push_back(',');
        s += to_string(p.second);
    }
    return s;
}

// BFS on grid (walls + boxes as obstacles) to get path from (sr,sc) to (tr,tc).
// Returns empty string if unreachable; otherwise return sequence of 'U','R','D','L'.
static string bfs_path_with_obstacles(const vector<string>& grid,
                                      const pair<int,int>& start,
                                      const pair<int,int>& target,
                                      const unordered_set<long long>& boxSet) {
    if (start == target) return string();
    int R = grid.size();
    int C = grid.empty() ? 0 : grid[0].size();
    auto inb = [&](int r, int c){ return r>=0 && r<R && c>=0 && c<C; };
    vector<int> vis(R*C, -1);
    queue<pair<int,int>> q;
    auto idx = [&](int r,int c){ return r*C + c; };
    q.push(start);
    vis[idx(start.first,start.second)] = -2; // root mark
    // store parent direction
    vector<int> pd(R*C, -1);
    while (!q.empty()) {
        auto cur = q.front(); q.pop();
        int r = cur.first, c = cur.second;
        for (int k=0;k<4;++k) {
            int nr = r + dr[k], nc = c + dc[k];
            if (!inb(nr,nc)) continue;
            if (grid[nr][nc] == '#') continue;
            long long key = ((long long)nr<<32) | (unsigned)nc;
            if (boxSet.find(key) != boxSet.end()) continue; // blocked by box
            int id = idx(nr,nc);
            if (vis[id] != -1) continue;
            vis[id] = idx(r,c);
            pd[id] = k; // came from direction k relative to parent -> meaning parent -> child used k
            if (nr == target.first && nc == target.second) {
                // reconstruct path
                string path;
                int curId = id;
                while (vis[curId] != -2) {
                    int dir = pd[curId];
                    // we stepped from parent to cur using dir; record that dir
                    path.push_back(dch[dir]);
                    curId = vis[curId];
                }
                reverse(path.begin(), path.end());
                return path;
            }
            q.push({nr,nc});
        }
    }
    return string();
}

// Compute set of reachable cells from start given boxes as obstacles, and store predecessor to reconstruct path to any reachable cell
// returns parent array and visited boolean
static void bfs_reachable(const vector<string>& grid,
                          const pair<int,int>& start,
                          const unordered_set<long long>& boxSet,
                          vector<int>& parent, int &rows, int &cols) {
    rows = grid.size();
    cols = grid.empty() ? 0 : grid[0].size();
    auto inb = [&](int r, int c){ return r>=0 && r<rows && c>=0 && c<cols; };
    parent.assign(rows*cols, -1);
    queue<pair<int,int>> q;
    auto idx = [&](int r,int c){ return r*cols + c; };
    q.push(start);
    parent[idx(start.first,start.second)] = -2;
    while (!q.empty()) {
        auto cur = q.front(); q.pop();
        int r = cur.first, c = cur.second;
        for (int k=0;k<4;++k) {
            int nr = r + dr[k], nc = c + dc[k];
            if (!inb(nr,nc)) continue;
            if (grid[nr][nc] == '#') continue;
            long long key = ((long long)nr<<32) | (unsigned)nc;
            if (boxSet.find(key) != boxSet.end()) continue;
            int id = idx(nr,nc);
            if (parent[id] != -1) continue;
            parent[id] = idx(r,c);
            q.push({nr,nc});
        }
    }
}

// Reconstruct path string from parent array: from start to target
static string reconstruct_from_parent(const vector<int>& parent, int cols,
                                      const pair<int,int>& start,
                                      const pair<int,int>& target) {
    auto idx = [&](int r,int c){ return r*cols + c; };
    int cur = idx(target.first, target.second);
    int startId = idx(start.first, start.second);
    if (parent[cur] == -1) return string(); // unreachable
    string path;
    while (parent[cur] != -2) {
        int p = parent[cur];
        int pr = p / cols, pc = p % cols;
        int cr = cur / cols, cc = cur % cols;
        // find direction from parent to cur
        int drc = cr - pr;
        int dcc = cc - pc;
        char ch = '?';
        if (drc == -1 && dcc == 0) ch = 'U';
        else if (drc == 1 && dcc == 0) ch = 'D';
        else if (drc == 0 && dcc == 1) ch = 'R';
        else if (drc == 0 && dcc == -1) ch = 'L';
        path.push_back(ch);
        cur = p;
    }
    reverse(path.begin(), path.end());
    return path;
}

/**
 * @brief  Solve the sokoban described by the grid
 * @note   Output string format: See project description
 * @param  &grid: The grid you read by `read_map'
 * @retval
 */
std::string solve(std::vector<std::string> &grid) {
    if (grid.empty()) return string("No solution!");
    int R = grid.size();
    int C = grid[0].size();

    pair<int,int> start = {-1,-1};
    vector<pair<int,int>> boxes;
    unordered_set<long long> targets; // set of target cells
    for (int r=0;r<R;++r) {
        for (int c=0;c<C;++c) {
            char ch = grid[r][c];
            if (ch == 'S') {
                start = {r,c};
                // treat as walkable
            } else if (ch == 'B') {
                boxes.emplace_back(r,c);
            } else if (ch == 'T') {
                targets.insert( ((long long)r<<32) | (unsigned)c );
            } else if (ch == 'R') { // box on target
                boxes.emplace_back(r,c);
                targets.insert( ((long long)r<<32) | (unsigned)c );
            }
            // '.' and '#' do nothing
        }
    }

    if (start.first == -1) return string("No solution!");
    if (boxes.empty()) return string(); // no moves needed: return empty route

    // If there are fewer targets than boxes, impossible
    if ((int)targets.size() < (int)boxes.size()) return string("No solution!");

    // solved check helper
    auto is_solved = [&](const vector<pair<int,int>>& bxs)->bool {
        for (auto &p: bxs) {
            long long key = ((long long)p.first<<32) | (unsigned)p.second;
            if (targets.find(key) == targets.end()) return false;
        }
        return true;
    };

    // BFS over states: state = player pos + boxes positions (unordered)
    struct Node {
        int pr, pc;
        vector<pair<int,int>> boxes;
        string path; // full path from start to here (walks and pushes)
    };

    queue<Node> q;
    unordered_set<string> visited;
    sort(boxes.begin(), boxes.end());
    string initCode = encode_state(start.first, start.second, boxes);
    visited.insert(initCode);
    q.push({start.first, start.second, boxes, string()});

    // limit runtime/visited to avoid infinite during very big cases (tunable)
    const size_t MAX_VISITED = 2000000; // safety cap
    while (!q.empty()) {
        Node cur = q.front(); q.pop();
        // solved?
        if (is_solved(cur.boxes)) {
            return cur.path;
        }
        // build box set for obstacles
        unordered_set<long long> boxSet;
        boxSet.reserve(cur.boxes.size()*2+10);
        for (auto &b: cur.boxes) {
            long long key = ((long long)b.first<<32) | (unsigned)b.second;
            boxSet.insert(key);
        }

        // compute reachable cells and parent to reconstruct paths
        vector<int> parent;
        int rows, cols;
        bfs_reachable(grid, {cur.pr, cur.pc}, boxSet, parent, rows, cols);

        // for each box, check four directions: if player can get to pushing position (box - dir)
        for (size_t i=0;i<cur.boxes.size();++i) {
            int br = cur.boxes[i].first, bc = cur.boxes[i].second;
            for (int k=0;k<4;++k) {
                int pr = br - dr[k], pc = bc - dc[k]; // player must stand here to push box in direction k
                int nr = br + dr[k], nc = bc + dc[k]; // destination cell for the box
                // bounds/walls checks for destination
                if (pr < 0 || pr >= R || pc < 0 || pc >= C) continue;
                if (nr < 0 || nr >= R || nc < 0 || nc >= C) continue;
                if (grid[nr][nc] == '#') continue;
                if (grid[pr][pc] == '#') continue;
                // destination must not be occupied by another box
                long long destKey = ((long long)nr<<32) | (unsigned)nc;
                if (boxSet.find(destKey) != boxSet.end()) continue;
                // player must be able to reach (pr,pc)
                int idpp = pr*cols + pc;
                if (parent[idpp] == -1) continue; // unreachable

                // reconstruct walking path from cur.pr,cur.pc to pr,pc
                string walk = reconstruct_from_parent(parent, cols, {cur.pr,cur.pc}, {pr,pc});
                // push char
                char pushc = dch[k];
                // form new boxes vector
                vector<pair<int,int>> newBoxes = cur.boxes;
                newBoxes[i] = {nr,nc};
                // new player position becomes the box's old position (br,bc)
                pair<int,int> newPlayer = {br, bc};
                // encode new state
                string code = encode_state(newPlayer.first, newPlayer.second, newBoxes);
                if (visited.find(code) != visited.end()) continue;
                // mark visited
                visited.insert(code);
                // append to queue
                string newPath = cur.path;
                // append walking moves
                if (!walk.empty()) newPath += walk;
                // append the push move
                newPath.push_back(pushc);
                q.push({newPlayer.first, newPlayer.second, newBoxes, std::move(newPath)});
                if (visited.size() > MAX_VISITED) {
                    // safety: give up ifexplosion of states
                    return string("No solution!");
                }
            }
        }
    }
    return string("No solution!");
}

// For big cases, paste your answers here (i.e. replace "ans for big 1" with your answer)
// Do not remove the first element, it should be left blank.
// NOTE: Ensure the order is correct!
// Your answer should look like "UUDDLLRR..."
const std::vector<std::string> answers = {
    "__leave_this_blank__", 
    "ans for big 1",
    "ans for big 2",
    "ans for big 3",
    "ans for big 4",
    "ans for big 5",
    "ans for big 6",
    "ans for big 7",
    "ans for big 8",
    "ans for big 9",
    "ans for big 10"
};

// Don't modify this.
std::string print_answer(int index) {
    if (index < 1 || index >= (int)answers.size()) {
        return "invalid";
    }
    return answers[(size_t)index];
}
