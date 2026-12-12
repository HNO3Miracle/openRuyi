# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yihong <yihong.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/go-openapi/strfmt

%global go_submodules %{expand:
github.com/go-openapi/strfmt 0.26.3
github.com/go-openapi/strfmt/internal/testintegration 0.26.3
}

Name:           go-github-go-openapi-strfmt
Version:        0.26.3
Release:        %autorelease
Summary:        openapi toolkit common string formats
License:        Apache-2.0
URL:            https://github.com/go-openapi/strfmt
# Module: github.com/go-openapi/strfmt@v0.26.3
#!RemoteAsset:  sha256:f64e27e0c8c45bc280229ad5ace205396832de45b4333cccff7d9fc1fe00b3a9
Source0:        https://proxy.golang.org/github.com/go-openapi/strfmt/@v/v0.26.3.zip#/module-0-v0.26.3.zip
# Module: github.com/go-openapi/strfmt/internal/testintegration@v0.26.3
#!RemoteAsset:  sha256:03b156b4eec847cb21c432c444424f199ada53ffa622d69bc181731f3ba4f3ae
Source2:        https://proxy.golang.org/github.com/go-openapi/strfmt/internal/testintegration/@v/v0.26.3.zip#/module-2-v0.26.3.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Backport the upstream hostname fix for Go 1.27's IDNA validation.
Patch2000:      2000-fix-hostname-go1.27-trailing-dot.patch

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/go-openapi/errors)
BuildRequires:  go(github.com/go-openapi/testify/v2/assert)
BuildRequires:  go(github.com/go-openapi/testify/v2/require)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/oklog/ulid/v2)
BuildRequires:  go(golang.org/x/net/idna)

Requires:       go(github.com/go-openapi/errors)
Requires:       go(github.com/go-viper/mapstructure/v2)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/oklog/ulid/v2)
Requires:       go(golang.org/x/net/idna)

%description
This package provides a set of OpenAPI/Swagger string-format helpers
(date-time, UUID, email, URI, MAC, …) used across the go-openapi
projects for marshalling and validating typed string values.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/go-openapi/strfmt"
cp -a "module-0/github.com/go-openapi/strfmt@v0.26.3/." "gopath/src/github.com/go-openapi/strfmt/"
install -D -p -m 0644 "module-0/github.com/go-openapi/strfmt@v0.26.3/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/github.com/go-openapi/strfmt/internal/testintegration"
cp -a "module-2/github.com/go-openapi/strfmt/internal/testintegration@v0.26.3/." "gopath/src/github.com/go-openapi/strfmt/internal/testintegration/"
install -D -p -m 0644 "module-2/github.com/go-openapi/strfmt/internal/testintegration@v0.26.3/LICENSE" "licenses/module-2/LICENSE"

patch -p1 -d "gopath/src/github.com/go-openapi/strfmt" < "%{PATCH2000}"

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
# The optional MongoDB integration (enable/mongodb) imports the unpackaged
# go.mongodb.org/mongo-driver and is not used by Prometheus (strfmt's core
# uses its internal bsonlite). Exclude it; all other tests still run.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E '.*/enable/mongodb.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
