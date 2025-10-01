"""
Author: Van Taylor
Purpose: Help engineers determine what pipes should be used for water flow. 
"""


def water_column_height(tower_height, tank_height):
    """Return the height of the water column
    Parameters
        tower_height: the total height of the water tower
        tank_height: the height of the walls of the tank at the top of the water tower
    Return: water_column_height
    """


    return (tower_height + ((3 * tank_height) / 4))


def earth_acceleration_of_gravity():
    """Return the accerlation of gravity from the earth.
    Parameters
        none
    Return the accerlation of gravity from the earth.
    """

    gravitational_constant = 6.67430 * (10**-11)
    mass_of_earth = 5.972 * (10**24)
    radius_of_earth = 6.37532639 * (10**6)
    return (gravitational_constant * mass_of_earth / (radius_of_earth **2))


def pressure_gain_from_water_height(height, gravity):
    """Return the presure gain from the height of the water tower.
    Parameters
        height: height of water column in meters
    Return: water pressure after taking earths gravity into account.
    """

    return ((998.2 * gravity * height) / 1000) 


def pressure_loss_from_pipe(pipe_diameter, pipe_length, friction_factor, fluid_velocity):
    """Return the presure loss from the friction of the walls of the pipe in kilopascals.
    Parameters
        pipe_diameter: The diameter of the pipe in meters.
        pipe_length: The total length of the pipe in meters.
        friction_factor: The friction factor of the pipe
        fluid_velocity: the Velocity of the water flowing through the pipe in meters/second.
    Return: the lost pressure in kilopascals. 
    """

    return ((-friction_factor * pipe_length * 998.2 * (fluid_velocity ** 2)) / (pipe_diameter * 2000))


def pressure_loss_from_fittings(fluid_velocity, quantity_fittings):
    """Return the presure loss from the friction of the fittings in the pipe in kilopascals.
    Parameters
        fluid_velocity: The velocity of the water flowing through the pipe in meters/second. 
        quantity_fittings: Quantity of fittings
    Return: the lost pressure in kilopascals. 
    """

    return ((-0.04 * 998.2 * (fluid_velocity ** 2) * quantity_fittings) / 2000)


def reynolds_number(hydraulic_diameter, fluid_velocity):
    """Return Reynolds number which is a unitless ratio of the inertial and viscous forces in a fluid.
    Parameters
        hydraulic_diameter: the hydraulic diameter of a pipe in meters. (for round pipes this number is equal to the pipes inner diameter)
        fluid_velocity: velocity of the water flowing through the pipe in meters/second. 
    Return: Reynolds number.
    """  

    return ((998.2 * hydraulic_diameter * fluid_velocity) / 0.0010016)


def pressure_loss_from_pipe_reduction(larger_diameter, fluid_velocity, reynolds_number, smaller_diameter):
    """Return the water pressure lost because of water moving from a pipe with a large diameter into a pipe with a smaller diameter.
    Parameter
        larger_diameter: diameter of larger pipe.
        fluid_velocity: velocity of the water flowing through the larger diameter pipe in meters/second.
        reynolds_number: Reynolds number that comes from the reynolds_number function
        smaller_diameter: diameter of smaller pipe.
    Return: pressure lost.
    """  

    k_constant = ((((0.1 + (50 / reynolds_number))) * (((larger_diameter / smaller_diameter)** 4 ) -1)))


    return ((k_constant * -1) * 998.2 * (fluid_velocity **2 ) / 2000)


PVC_SCHED80_INNER_DIAMETER = 0.28687 # (meters)  11.294 inches
PVC_SCHED80_FRICTION_FACTOR = 0.013  # (unitless)
SUPPLY_VELOCITY = 1.65               # (meters / second)
HDPE_SDR11_INNER_DIAMETER = 0.048692 # (meters)  1.917 inches
HDPE_SDR11_FRICTION_FACTOR = 0.018   # (unitless)
HOUSEHOLD_VELOCITY = 1.75            # (meters / second)
def main():
    tower_height = float(input("Height of water tower (meters): "))
    tank_height = float(input("Height of water tank walls (meters): "))
    length1 = float(input("Length of supply pipe from tank to lot (meters): "))
    quantity_angles = int(input("Number of 90° angles in supply pipe: "))
    length2 = float(input("Length of pipe from supply to house (meters): "))
    water_height = water_column_height(tower_height, tank_height)
    gravity = earth_acceleration_of_gravity()
    pressure = pressure_gain_from_water_height(water_height, gravity)
    diameter = PVC_SCHED80_INNER_DIAMETER
    friction = PVC_SCHED80_FRICTION_FACTOR
    velocity = SUPPLY_VELOCITY
    reynolds = reynolds_number(diameter, velocity)
    loss = pressure_loss_from_pipe(diameter, length1, friction, velocity)
    pressure += loss
    loss = pressure_loss_from_fittings(velocity, quantity_angles)
    pressure += loss
    loss = pressure_loss_from_pipe_reduction(diameter,
            velocity, reynolds, HDPE_SDR11_INNER_DIAMETER)
    pressure += loss
    diameter = HDPE_SDR11_INNER_DIAMETER
    friction = HDPE_SDR11_FRICTION_FACTOR
    velocity = HOUSEHOLD_VELOCITY
    loss = pressure_loss_from_pipe(diameter, length2, friction, velocity)
    pressure += loss
    print(f"Pressure at house: {pressure:.1f} kilopascals")
if __name__ == "__main__":
    main()



