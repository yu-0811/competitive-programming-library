---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp/template.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n#pragma GCC target(\"avx2\")\n#pragma GCC optimize(\"O3\"\
    )\n#pragma GCC optimize(\"unroll-loops\")\n\n#define rep(i, n) for (int i = 0;\
    \ i < (int)(n); i++)\nusing ll = long long;\nusing u64 = unsigned long long;\n\
    #define all(x) (x).begin(), (x).end()\n#define rall(x) (x).rbegin(), (x).rend()\n\
    #define el '\\n'\n#define sp ' '\n#define YN(text) cout << (text ? \"Yes\" : \"\
    No\") << el;\n#define ANS cout << ans << el;\n#define pqmax(...) priority_queue<__VA_ARGS__>\n\
    #define pqmin(...) priority_queue<__VA_ARGS__, vector<__VA_ARGS__>, greater<__VA_ARGS__>>\n\
    const ll inf = 4e18;\nconst ll MOD = 998244353;\nconst ll dx[4] = {1, 0, -1, 0};\n\
    const ll dy[4] = {0, 1, 0, -1};\nconst ll DX[8] = {1, 1, 0, -1, -1, -1, 0, 1};\n\
    const ll DY[8] = {0, 1, 1, 1, 0, -1, -1, -1};\ntemplate <class T> bool chmax(T&\
    \ a, const T& b) { if (a < b) { a = b; return true; } return false; }\ntemplate\
    \ <class T> bool chmin(T& a, const T& b) { if (a > b) { a = b; return true; }\
    \ return false; }\n\n\nint main() {\n    ios::sync_with_stdio(false);cin.tie(nullptr);\n\
    \n    return 0;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n#pragma GCC target(\"avx2\"\
    )\n#pragma GCC optimize(\"O3\")\n#pragma GCC optimize(\"unroll-loops\")\n\n#define\
    \ rep(i, n) for (int i = 0; i < (int)(n); i++)\nusing ll = long long;\nusing u64\
    \ = unsigned long long;\n#define all(x) (x).begin(), (x).end()\n#define rall(x)\
    \ (x).rbegin(), (x).rend()\n#define el '\\n'\n#define sp ' '\n#define YN(text)\
    \ cout << (text ? \"Yes\" : \"No\") << el;\n#define ANS cout << ans << el;\n#define\
    \ pqmax(...) priority_queue<__VA_ARGS__>\n#define pqmin(...) priority_queue<__VA_ARGS__,\
    \ vector<__VA_ARGS__>, greater<__VA_ARGS__>>\nconst ll inf = 4e18;\nconst ll MOD\
    \ = 998244353;\nconst ll dx[4] = {1, 0, -1, 0};\nconst ll dy[4] = {0, 1, 0, -1};\n\
    const ll DX[8] = {1, 1, 0, -1, -1, -1, 0, 1};\nconst ll DY[8] = {0, 1, 1, 1, 0,\
    \ -1, -1, -1};\ntemplate <class T> bool chmax(T& a, const T& b) { if (a < b) {\
    \ a = b; return true; } return false; }\ntemplate <class T> bool chmin(T& a, const\
    \ T& b) { if (a > b) { a = b; return true; } return false; }\n\n\nint main() {\n\
    \    ios::sync_with_stdio(false);cin.tie(nullptr);\n\n    return 0;\n}"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp/template.cpp
  requiredBy: []
  timestamp: '2026-12-11 16:29:36+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp/template.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp/template.cpp
- /library/algorithm_library/cpp/template.cpp.html
title: algorithm_library/cpp/template.cpp
---
