# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/jbuchbinder/go-gmetric

%global go_submodules %{expand:
github.com/jbuchbinder/go-gmetric 0+git20260819.6d69d61
github.com/jbuchbinder/go-gmetric/gmetric 0+git20261213.6d69d61
}

Name:           go-github-jbuchbinder-go-gmetric
Version:        0+git20260819.6d69d61
Release:        %autorelease
Summary:        Native Ganglia gmetric sender for Go
License:        Apache-2.0
URL:            https://github.com/jbuchbinder/go-gmetric
# Module: github.com/jbuchbinder/go-gmetric@v0.0.0-20210303203127-6d69d618f698
#!RemoteAsset:  sha256:c7c8c6efa1c97cfde77e8ea4d3cd127a094174b04198febd78012c633479bb16
Source0:        https://proxy.golang.org/github.com/jbuchbinder/go-gmetric/@v/v0.0.0-20210303203127-6d69d618f698.zip#/module-0-v0.0.0-20210303203127-6d69d618f698.zip
# Module: github.com/jbuchbinder/go-gmetric/gmetric@v0.0.0-20210303203127-6d69d618f698
#!RemoteAsset:  sha256:2d579afba3a7786c34621e438f90809d01db2df62e426fb401cb2ae43cba01ce
Source1:        https://proxy.golang.org/github.com/jbuchbinder/go-gmetric/gmetric/@v/v0.0.0-20210303203127-6d69d618f698.zip#/module-1-v0.0.0-20210303203127-6d69d618f698.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(github.com/jbuchbinder/go-gmetric) = 0+git20260819.6d69d61

%description
Go-gmetric provides native support for sending Ganglia gmetric packets from
Go applications.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/jbuchbinder/go-gmetric"
cp -a "module-0/github.com/jbuchbinder/go-gmetric@v0.0.0-20210303203127-6d69d618f698/." "gopath/src/github.com/jbuchbinder/go-gmetric/"
install -D -p -m 0644 "module-0/github.com/jbuchbinder/go-gmetric@v0.0.0-20210303203127-6d69d618f698/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/jbuchbinder/go-gmetric/gmetric"
cp -a "module-1/github.com/jbuchbinder/go-gmetric/gmetric@v0.0.0-20210303203127-6d69d618f698/." "gopath/src/github.com/jbuchbinder/go-gmetric/gmetric/"
install -D -p -m 0644 "module-1/github.com/jbuchbinder/go-gmetric/gmetric@v0.0.0-20210303203127-6d69d618f698/LICENSE" "licenses/module-1/LICENSE"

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
%{__go} test %{go_test_flags_default} "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
