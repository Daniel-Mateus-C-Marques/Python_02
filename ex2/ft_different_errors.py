#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_different_errors.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/26 15:21:56 by danicamp            #+#    #+#            #
#   Updated: 2026/06/26 15:56:38 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def garden_operations(operation_number: int) -> None:

    try:
        if operation_number == 0:
            print("Testing operation 0...")
            int("abc")
        elif operation_number == 1:
            print("Testing operation 1...")
            10 / 0
        elif operation_number == 2:
            print("Testing operation 2...")
            open("/non/existent/file", "r")
        elif operation_number == 3:
            print("Testing operation 3...")
            "Daniel" + 10
        else:
            print(f"Testing operation {operation_number}...")
            print("Operation completed successfully")
    except Exception as e:
        if operation_number == 0:
            print(f"Caught ValueError: {e}")
        elif operation_number == 1:
            print(f"Caught ZeroDivisionError: {e}")
        elif operation_number == 2:
            print(f"Caught FileNotFoundError: {e}")
        elif operation_number == 3:
            print(f"Caught TypeError: {e}")
        else:
            return


def test_error_types() -> None:
    garden_operations(0)
    garden_operations(1)
    garden_operations(2)
    garden_operations(3)
    garden_operations(4)


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print("")
    print("All error types tested successfully!")
