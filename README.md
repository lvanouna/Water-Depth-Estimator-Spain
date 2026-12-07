# Water Depth Estimator — Spain

## ⬇️ [Download for Windows](https://github.com/lvanouna/Water-Depth-Estimator-Spain/releases/latest/download/OceanWindsDepthEstimator.exe)

A Python-based offshore depth estimator developed as a personal project for an Ocean Winds interview.

The program takes a project latitude, a Spanish province, and a nearby coastal reference to estimate the project's longitude using geocoding. It then checks the resulting coordinates against a land/sea mask and retrieves an estimated water depth from EMODnet Bathymetry data.

Users can manually shift the coordinates 18 km further offshore and query the bathymetry again, allowing them to explore approximate water depths at different distances from the coast. This can be useful for preliminary exploration of potential offshore wind sites, particularly those suitable for floating turbine systems.
