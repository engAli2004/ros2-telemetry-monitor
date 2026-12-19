from setuptools import find_packages, setup

package_name = 'robot_health_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ali Nasser Aldine',
    maintainer_email='eng.naserddine2004@gmail.com',
    description='Estimates motor temperature and battery level from odometry and publishes them for a Foxglove dashboard',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'diagnostic_node = robot_health_monitor.diagnostic_node:main'
        ],
   },
)
