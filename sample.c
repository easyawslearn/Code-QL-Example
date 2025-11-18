#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

// Hardcoded credentials (SAST: Hardcoded secret)
#define DB_USERNAME "admin"
#define DB_PASSWORD "123456"

// Simulated vulnerable dependency (Old OpenSSL)
// SAST will detect usage of outdated crypto if scanned.
// #include <openssl/md4.h> // OLD - insecure hash

void insecure_sql_query(char *userInput) {
    char query[512];
    // SQL Injection
    sprintf(query, "SELECT * FROM users WHERE name='%s';", userInput);
    printf("Executing Query: %s\n", query);
}

void buffer_overflow_example() {
    char buff[10];
    // Buffer overflow (unsafe function)
    gets(buff);
    printf("You entered: %s\n", buff);
}

void command_injection(char *cmd) {
    char command[256];
    // Command Injection
    sprintf(command, "bash -c '%s'", cmd);
    system(command);
}

void path_traversal(char *filename) {
    char filepath[300];
    // Path Traversal: no validation
    sprintf(filepath, "/var/data/%s", filename);
    FILE *f = fopen(filepath, "r");
    if (f) {
        printf("Opened file: %s\n", filepath);
        fclose(f);
    }
}

void insecure_random() {
    // Insecure random
    int otp = rand();
    printf("Generated OTP: %d\n", otp);
}

void null_pointer_deref() {
    char *ptr = NULL;
    // Null pointer dereference
    printf("%c\n", *ptr);
}

void use_after_free() {
    char *data = malloc(50);
    strcpy(data, "Test data");
    free(data);
    // Use-after-free
    printf("Data: %s\n", data);
}

void memory_leak() {
    char *data = malloc(100);
    strcpy(data, "Leaked data");
    printf("%s\n", data);
    // Memory leak: free() missing
}

void format_string_vuln(char *userInput) {
    // Format string vulnerability
    printf(userInput);
}

void integer_overflow() {
    int a = 2147483600;
    int b = 10000;
    int c = a + b; // Overflow
    printf("Result: %d\n", c);
}

int main() {
    char input[200];

    printf("Enter name for SQL query: ");
    gets(input);
    insecure_sql_query(input);

    printf("\nBuffer overflow test:\n");
    buffer_overflow_example();

    printf("\nEnter a command to execute (dangerous): ");
    gets(input);
    command_injection(input);

    printf("\nEnter filename for path traversal: ");
    gets(input);
    path_traversal(input);

    insecure_random();
    null_pointer_deref();
    use_after_free();
    memory_leak();

    printf("\nFormat string test: ");
    gets(input);
    format_string_vuln(input);

    integer_overflow();

    return 0;
}
