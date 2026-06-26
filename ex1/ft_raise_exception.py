#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_raise_exception.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/26 14:05:45 by danicamp            #+#    #+#            #
#   Updated: 2026/06/26 14:32:33 by danicamp           ###   ########.fr      #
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

    try:
        temperature = input_temperature("100")
    except Exception as e:
        print("Input data is '100'")
        print("Caught input_temperature error: "
              f"{e}")
        print("")
    else:
        print("Input data is '100'")
        print(f"Temperature is now {temperature}°C")
        print("")

    try:
        temperature = input_temperature("-50")
    except Exception as e:
        print("Input data is '-50'")
        print("Caught input_temperature error: "
              f"{e}")
        print("")
    else:
        print("Input data is '-50'")
        print(f"Temperature is now {temperature}°C")
        print("")


def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if temp > 40:
        raise ValueError(f"Caught input_temperature error: {temp}°C "
                         "is too hot for plants (max 40°C)")
    elif temp < 0:
        raise ValueError(f"Caught input_temperature error: {temp}°C "
                         "is too cold for plants (min 0°C)")
    return temp


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print("")
    test_temperature()
    print("All tests completed - program didn't crash!")
