from setuptools import find_packages, setup

package_name = 'my_template_pkg'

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
    maintainer='aayush1819',
    maintainer_email='aayush1819@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            
            "Node_Name = my_template_pkg.Node_Templete:main",
            "Node_Topic_Name = my_template_pkg.Topic_templete:main",
            "Node_Subscrieber_Name = my_template_pkg.Subscrieber_templete:main",
            "Node_Service_Name = my_template_pkg.service_templete:main",
            "Client_Node_Name = my_template_pkg.client_templete:main",
            "parameter_node = my_template_pkg.Parameter:main"
        ],
    },
)
