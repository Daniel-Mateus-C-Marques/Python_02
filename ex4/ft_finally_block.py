#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_finally_block.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/26 17:53:29 by danicamp            #+#    #+#            #
#   Updated: 2026/06/26 18:19:45 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class PlantError(Exception):
    pass


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError("Caught PlantError: Invalid plant name to water: "
                         f"'{plant_name}'")
    else:
        print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    print("Testing valid plants...")

    try:
        print("Opening watering system")
        water_plant("Tomato")
        water_plant("Lettuce")
        water_plant("Carrots")
    except PlantError as e:
        print(f"{e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")

    print("")

    print("Testing invalid plants...")
    try:
        print("Opening watering system")
        water_plant("Tomato")
        water_plant("lettuce")
        water_plant("Carrots")
    except PlantError as e:
        print(f"{e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")
    print("")


if __name__ == "__main__":
    test_watering_system()
    print("Cleanup always happens, even with errors!")
