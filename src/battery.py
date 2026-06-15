class Battery:
    """
    Simulates a Battery Energy Storage System (BESS).
    """
    
    def __init__(self, capacity_kwh=20.0, min_soc=0.2, max_soc=0.9, efficiency=0.95):
        """
        Initializes the battery with safety limits.
        
        :param capacity_kwh: Total size of the battery in Kilowatt-hours.
        :param min_soc: Minimum State of Charge (20%) to prevent damage.
        :param max_soc: Maximum State of Charge (90%) to prevent overcharging.
        :param efficiency: Efficiency of charge/discharge (95%).
        """
        self.capacity_kwh = capacity_kwh
        self.min_charge = capacity_kwh * min_soc
        self.max_charge = capacity_kwh * max_soc
        self.efficiency = efficiency
        
        # Start the simulation with a half-full battery
        self.current_charge = capacity_kwh * 0.5

    def charge(self, available_power):
        """Charges the battery, returning the amount actually stored."""
        # How much empty space is left in the bucket?
        room_left = self.max_charge - self.current_charge
        
        # Apply efficiency loss (energy lost as heat)
        power_after_losses = available_power * self.efficiency
        
        # We can only store what we have room for
        actual_charge = min(power_after_losses, room_left)
        
        self.current_charge += actual_charge
        return actual_charge
        
    def discharge(self, requested_power):
        """Discharges the battery to meet demand, returning the amount provided."""
        # How much power are we legally allowed to take out?
        available_to_give = self.current_charge - self.min_charge
        
        # Because of efficiency loss, we have to pull MORE energy out of the 
        # battery than the house actually receives
        power_needed_from_battery = requested_power / self.efficiency
        
        # We can only provide what we actually have
        actual_discharge = min(power_needed_from_battery, available_to_give)
        
        self.current_charge -= actual_discharge
        
        # Return the actual usable power the house receives
        return actual_discharge * self.efficiency