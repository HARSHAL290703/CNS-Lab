#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 1. Caesar Cipher (shift by fixed number)
string caesar_encrypt(string text, int shift) {
    string result = "";
    for (char ch : text) {
        if (isalpha(ch)) {
            char base = isupper(ch) ? 'A' : 'a';
            result += char((ch - base + shift) % 26 + base);
        } else {
            result += ch;
        }
    }
    return result;
}

// 2. Monoalphabetic Cipher (using key-value pairs)
string monoalphabetic_encrypt(string text, string key_map) {
    string result = "";
    for (char ch : text) {
        if (isalpha(ch)) {
            char upper = toupper(ch);
            result += key_map[upper - 'A'];
        } else {
            result += ch;
        }
    }
    return result;
}

// 3. Vigenere Cipher (each letter decides shift based on key)
string vigenere_encrypt(string plaintext, string key) {
    string cipher = "";
    int key_len = key.length();
    for (int i = 0; i < plaintext.length(); i++) {
        char ch = toupper(plaintext[i]);
        if (isalpha(ch)) {
            int shift = toupper(key[i % key_len]) - 'A';
            cipher += char((ch - 'A' + shift) % 26 + 'A');
        } else {
            cipher += ch;
        }
    }
    return cipher;
}

// 4. Rail Fence Cipher (zig-zag pattern)
string rail_fence_encrypt(string text, int key) {
    if (key == 1) return text;
    vector<string> rail(key);
    int row = 0;
    bool down = false;

    for (char ch : text) {
        rail[row] += ch;
        if (row == 0 || row == key - 1)
            down = !down;
        row += down ? 1 : -1;
    }

    string result = "";
    for (string line : rail)
        result += line;

    return result;
}

// 5. Vernam Cipher (XOR with key)
string vernam_encrypt(string plaintext, string key) {
    string cipher = "";
    for (int i = 0; i < plaintext.length(); i++) {
        char p = toupper(plaintext[i]);
        char k = toupper(key[i]);
        cipher += char(((p - 'A') ^ (k - 'A')) + 'A');
    }
    return cipher;
}

// ---- MAIN TESTING ----
int main() {
    string plain = "HARSHAL";

    cout << "Caesar Cipher: " << caesar_encrypt(plain, 3) << endl;

    string key_map = "QWERTYUIOPASDFGHJKLZXCVBNM";
    cout << "Monoalphabetic: " << monoalphabetic_encrypt(plain, key_map) << endl;

    cout << "Vigenere Cipher: " << vigenere_encrypt(plain, "KEY") << endl;

    cout << "Rail Fence Cipher: " << rail_fence_encrypt("HELLO WORLD", 2) << endl;

    cout << "Vernam Cipher: " << vernam_encrypt("HELLO", "XMCKL") << endl;

    return 0;
}
