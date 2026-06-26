#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_first_exception.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/26 13:12:11 by danicamp            #+#    #+#            #
#   Updated: 2026/06/26 14:03:25 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def test_temperature() -> None:
    try:
        temperature = input_temperature("25")
    except Exception as e:
        print("Input data is '25'")
        print("Caught input_temperature error: "
              f"{e}")
        print("")
    else:
        print("Input data is '25'")
        print(f"Temperature is now {temperature}°C")
        print("")
    try:
        temperature = input_temperature("abc")
    except Exception as e:
        print("Input data is 'abc'")
        print("Caught input_temperature error: "
              f"{e}")
        print("")
    else:
        print("Input data is 'abc'")
        print(f"Temperature is now {temperature}°C")
        print("")


def input_temperature(temp_str: str) -> int:
    return int(temp_str)


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print("")
    test_temperature()
    print("All tests completed - program didn't crash!")
