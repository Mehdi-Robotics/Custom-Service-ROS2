from setuptools import find_packages, setup

package_name = 'custom_service_ros2'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mehdi-Robotics',
    maintainer_email='mehdi-robotics@users.noreply.github.com',
    description='Service server et client utilisant un service personnalisé ComputeDistance',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'distance_server = custom_service_ros2.distance_server:main',
            'distance_client = custom_service_ros2.distance_client:main',
        ],
    },
)
