# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/huandu/go-clone

%global go_submodules %{expand:
github.com/huandu/go-clone 1.7.3
github.com/huandu/go-clone/generic 1.7.3
}

Name:           go-github-huandu-go-clone
Version:        1.7.3
Release:        %autorelease
Summary:        Deep and shallow cloning of Go values
License:        MIT
URL:            https://github.com/huandu/go-clone
# Module: github.com/huandu/go-clone@v1.7.3
#!RemoteAsset:  sha256:b54b860f17cec28e610a4ebbbc01d06271ed986f3aafa30c81ffa9b02197183b
Source0:        https://proxy.golang.org/github.com/huandu/go-clone/@v/v1.7.3.zip#/module-0-v1.7.3.zip
# Module: github.com/huandu/go-clone/generic@v1.7.3
#!RemoteAsset:  sha256:e75185260c7d8e43bffd0de92edd25be0cb9e3d1d823ad2929ff4534a029a3d3
Source1:        https://proxy.golang.org/github.com/huandu/go-clone/generic/@v/v1.7.3.zip#/module-1-v1.7.3.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.18
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/huandu/go-assert)

%description
This library creates deep or shallow copies of Go values, with support for
custom clone functions and allocators. The source includes its generic API
and the upstream tests.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/huandu/go-clone"
cp -a "module-0/github.com/huandu/go-clone@v1.7.3/." "gopath/src/github.com/huandu/go-clone/"
install -D -p -m 0644 "module-0/github.com/huandu/go-clone@v1.7.3/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/huandu/go-clone/generic"
cp -a "module-1/github.com/huandu/go-clone/generic@v1.7.3/." "gopath/src/github.com/huandu/go-clone/generic/"
install -D -p -m 0644 "module-1/github.com/huandu/go-clone/generic@v1.7.3/LICENSE" "licenses/module-1/LICENSE"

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
