from setuptools import find_packages, setup

package_name = 'rm_exam'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='zmh',
    maintainer_email='zmh@todo.todo',
    description='ROS 2 exam package',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'command_pub = rm_exam.command_pub:main',
            'command_stat = rm_exam.command_stat:main',
            'sum_server = rm_exam.sum_server:main',
        ],
    },
)

