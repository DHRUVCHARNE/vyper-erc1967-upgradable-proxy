from src import ERC1967,counter_one,counter_two
import boa
import warnings

def deploy():
    impl=counter_one.deploy()
    proxy=ERC1967.deploy(impl.address,boa.env.eoa)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        proxy_with_abi=counter_one.at(proxy.address)
        proxy_with_abi.set_number(21)
        proxy_with_abi.set_bool(True)
    print(f"Proxy Version: {proxy_with_abi.version()}\n")
    print(proxy_with_abi.number())
    print(proxy_with_abi.my_bool())
    print(impl.number())
    impl2=counter_two.deploy()
    proxy.upgrade_to(impl2.address)
    print(f"Proxy Version: {proxy_with_abi.version()}\n")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        proxy_with_abi=counter_two.at(proxy.address)
        proxy_with_abi.set_number(24)
        proxy_with_abi.set_bool(True)
    print(proxy_with_abi.number())
    print(impl.number())
    print(impl.my_bool())

def moccasin_main():
    deploy()