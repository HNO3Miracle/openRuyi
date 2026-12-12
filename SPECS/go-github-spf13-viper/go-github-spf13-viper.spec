# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/spf13/viper

%global go_submodules %{expand:
github.com/spf13/viper 1.21.0
}

Name:           go-github-spf13-viper
Version:        1.21.0
Release:        %autorelease
Summary:        Go configuration with fangs
License:        MIT
URL:            https://github.com/spf13/viper
# Module: github.com/spf13/viper@v1.21.0
#!RemoteAsset:  sha256:4096e4ccdbb74027c49f0dfede6d67193053b0d1c1ecce57543cf3dacc7b249e
Source0:        https://proxy.golang.org/github.com/spf13/viper/@v/v1.21.0.zip#/module-0-v1.21.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.23.8
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/pelletier/go-toml/v2)
BuildRequires:  go(github.com/sagikazarmark/locafero)
BuildRequires:  go(github.com/spf13/afero)
BuildRequires:  go(github.com/spf13/cast)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/subosito/gotenv)
BuildRequires:  go(go.yaml.in/yaml/v3)

Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/go-viper/mapstructure/v2)
Requires:       go(github.com/pelletier/go-toml/v2)
Requires:       go(github.com/sagikazarmark/locafero)
Requires:       go(github.com/spf13/afero)
Requires:       go(github.com/spf13/cast)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/subosito/gotenv)
Requires:       go(go.yaml.in/yaml/v3)

%description
Viper is a complete configuration solution for Go applications including
12-Factor apps (https://12factor.net/#the_twelve_factors). It is
designed
to work within any application, and can handle all types of
configuration needs and formats. It supports:

 * setting defaults
 * setting explicit values
 * reading config files
 * dynamic discovery of config files across multiple locations
 * reading from environment variables
 * reading from remote systems (e.g. Etcd or Consul)
 * reading from command line flags
 * reading from buffers
 * live watching and updating configuration
 * aliasing configuration keys for easy refactoring

Viper can be thought of as a registry for all of your applications'
configuration needs.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/spf13/viper"
cp -a "module-0/github.com/spf13/viper@v1.21.0/." "gopath/src/github.com/spf13/viper/"
install -D -p -m 0644 "module-0/github.com/spf13/viper@v1.21.0/LICENSE" "licenses/module-0/LICENSE"

%build

%install
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
mkdir -p "%{buildroot}%{go_sys_gopath}/%{go_import_path}"
cp -a "gopath/src/%{go_import_path}/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/"
%go_generate_provides -i %{go_import_path} -v %{version}

%check
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
export GOPATH="$PWD/gopath:%{gopath}"
export GOCACHE="$PWD/.gocache"
# The optional remote provider needs unpackaged dependencies; skip its tests.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/spf13/viper/remote')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
