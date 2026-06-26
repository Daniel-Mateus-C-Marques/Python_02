#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_custom_errors.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/26 15:57:38 by danicamp            #+#    #+#            #
#   Updated: 2026/06/26 17:46:48 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class GardenError(Exception):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def tomato() -> None:
    raise PlantError("The tomato plant is wilting!")


def water() -> None:
    raise WaterError("Not enough water in the tank!")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    print("Testing PlantError...")
    try:
        tomato()
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    print("")
    print("Testing WaterError...")
    try:
        water()
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    print("")
    print("Testing catching all garden errors...")
    try:
        tomato()
    except PlantError as e:
        print(f"Caught GardenError: {e}")
    try:
        water()
    except WaterError as e:
        print(f"Caught GardenError: {e}")
    print("")
    print("Testing catching default message GardenError...")
    try:
        raise PlantError()
    except PlantError as e:
        print(f"{e}")
    print("")
    print("All custom error types work correctly!")
