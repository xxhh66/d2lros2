from setuptools import find_packages, setup

package_name = 'hello_node_pkg'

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
    maintainer='ubuntu22',
    maintainer_email='ubuntu22@todo.todo',
    description='TODO: Package description',
    license='Apacahe-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'hello_node = hello_node_pkg.HelloNode:HelloNode',
            'person_node = hello_node_pkg.person_node:main',
            'write_node = hello_node_pkg.write_node:main',
        ],
    },
)
