class PVSystem:
    """
    Simulates a Photovoltaic (Solar Panel) array.
    """
    
    def __init__(self, total_area=50.0, efficiency=0.18, performance_ratio=0.75):
        """
        Initializes the solar panel system with physical constraints.
        
        :param total_area: Total area of panels in square meters (m^2).
        :param efficiency: Conversion efficiency of the panels (0.18 = 18%).
        :param performance_ratio: Accounts for system losses like dust and heat.
        """
        self.total_area = total_area
        self.efficiency = efficiency
        self.performance_ratio = performance_ratio
        
    def calculate_power(self, irradiance_wh_m2):
        """
        Calculates the electrical power output based on current sunlight.
        
        :param irradiance_wh_m2: Solar irradiance from NASA data.
        :return: Power generated in kilowatts (kW).
        """
        # Convert Irradiance from Watt-hours to simply Watts for the calculation
        irradiance_w = irradiance_wh_m2 
        
        # The core physics formula
        power_watts = irradiance_w * self.total_area * self.efficiency * self.performance_ratio
        
        # Convert Watts to Kilowatts (kW) for standard grid measurement
        power_kw = power_watts / 1000.0
        
        return power_kw