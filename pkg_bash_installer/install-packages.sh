#!/bin/bash
# for a new pc build
# installing non-default packages you know you will want.
# it uses an external file to list the desire packages so
# they don't need to be hard-coded into the script.

# getting directory the script & list live in to ensure
# everything is found.
working_dir=$(dirname $0)
list_path="$working_dir/package_list.txt"
package_list=''

parse_list()
    # a function converting vertical list of packages
    # to single string
    for P in $(cat $list_path); do
        package_list="$package_list $P"
    done

install_packages()
    # a function allowing run on different platforms
    if [[ $(ls /usr/bin/apt) ]]; then
        sudo apt install -y $package_list
    elif [[ $(ls /usr/bin/dnf) ]]; then
        sudo dnf install -y $package_list
    fi

parse_list
install_packages

# this isn't very fancy or complicated, but seemed like
# a decent thing to start with, and it works. this script
# is too basic to really justify using functions, but i like them.