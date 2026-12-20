from setuptools import find_packages, setup

package_name = 'motor_control_sim'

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
    maintainer='minhaj',
    maintainer_email='minhaj@example.com',
    description='Underwater robot motor control simulation',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'motor_controller = motor_control_sim.motor_controller:main',
            'keyboard_control = motor_control_sim.keyboard_control:main',
        ],
    },
)