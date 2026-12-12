# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/go-openapi/swag

%global go_submodules %{expand:
github.com/go-openapi/swag 0.26.1
github.com/go-openapi/swag/cmdutils 0.26.1
github.com/go-openapi/swag/conv 0.26.1
github.com/go-openapi/swag/fileutils 0.26.1
github.com/go-openapi/swag/jsonname 0.26.1
github.com/go-openapi/swag/jsonutils 0.26.1
github.com/go-openapi/swag/jsonutils/adapters/easyjson 0.26.1
github.com/go-openapi/swag/jsonutils/adapters/testintegration 0.26.1
github.com/go-openapi/swag/jsonutils/adapters/testintegration/benchmarks 0.26.1
github.com/go-openapi/swag/jsonutils/fixtures_test 0.26.1
github.com/go-openapi/swag/loading 0.26.1
github.com/go-openapi/swag/mangling 0.26.1
github.com/go-openapi/swag/netutils 0.26.1
github.com/go-openapi/swag/stringutils 0.26.1
github.com/go-openapi/swag/typeutils 0.26.1
github.com/go-openapi/swag/yamlutils 0.26.1
}

Name:           go-github-go-openapi-swag
Version:        0.26.1
Release:        %autorelease
Summary:        Helper functions for go-openapi projects
License:        Apache-2.0
URL:            https://github.com/go-openapi/swag
# Module: github.com/go-openapi/swag@v0.26.1
#!RemoteAsset:  sha256:dbb1f35052a5ded3c3f931b5d45f445536d44fa731cccc4dd109a91767be3d72
Source0:        https://proxy.golang.org/github.com/go-openapi/swag/@v/v0.26.1.zip#/module-0-v0.26.1.zip
# Module: github.com/go-openapi/swag/cmdutils@v0.26.1
#!RemoteAsset:  sha256:5fbbd5a9d46b155bb9d04e7572240ccd31d3c78bff300a1169115cfde4bcbac4
Source1:        https://proxy.golang.org/github.com/go-openapi/swag/cmdutils/@v/v0.26.1.zip#/module-1-v0.26.1.zip
# Module: github.com/go-openapi/swag/conv@v0.26.1
#!RemoteAsset:  sha256:c9c8f5d89f1118ead16357822eb93c679721ae6dfd294e609dd9335bb9f6528d
Source2:        https://proxy.golang.org/github.com/go-openapi/swag/conv/@v/v0.26.1.zip#/module-2-v0.26.1.zip
# Module: github.com/go-openapi/swag/fileutils@v0.26.1
#!RemoteAsset:  sha256:c99b76de99731002435af7a021ce9ed6cd6882afb4ec56d20661ce4f394b6f07
Source3:        https://proxy.golang.org/github.com/go-openapi/swag/fileutils/@v/v0.26.1.zip#/module-3-v0.26.1.zip
# Module: github.com/go-openapi/swag/jsonname@v0.26.1
#!RemoteAsset:  sha256:e6c28ba471827e89fd0b17bbb88f8fea0aaae842ede7f9810e73b5055d942de9
Source4:        https://proxy.golang.org/github.com/go-openapi/swag/jsonname/@v/v0.26.1.zip#/module-4-v0.26.1.zip
# Module: github.com/go-openapi/swag/jsonutils@v0.26.1
#!RemoteAsset:  sha256:ef454c15b17037ccc1e52c22c1d18e15eff25cb671e0da0355c8e455b9ca2193
Source5:        https://proxy.golang.org/github.com/go-openapi/swag/jsonutils/@v/v0.26.1.zip#/module-5-v0.26.1.zip
# Module: github.com/go-openapi/swag/jsonutils/adapters/easyjson@v0.26.1
#!RemoteAsset:  sha256:7d4c0c8dfcc9d38250d6dfd41862f959a58735ed56280fea1823e2ca4f00e911
Source6:        https://proxy.golang.org/github.com/go-openapi/swag/jsonutils/adapters/easyjson/@v/v0.26.1.zip#/module-6-v0.26.1.zip
# Module: github.com/go-openapi/swag/jsonutils/adapters/testintegration@v0.26.1
#!RemoteAsset:  sha256:c6e95a5eb8448c2ae6b77569ee162238db2ad3ca50489e6dd54b4638559f37f7
Source7:        https://proxy.golang.org/github.com/go-openapi/swag/jsonutils/adapters/testintegration/@v/v0.26.1.zip#/module-7-v0.26.1.zip
# Module: github.com/go-openapi/swag/jsonutils/adapters/testintegration/benchmarks@v0.26.1
#!RemoteAsset:  sha256:2691b318b4597aba34b6ab28fe807e1103b4bc41222b39b02e69efa2f4d9f7a6
Source8:        https://proxy.golang.org/github.com/go-openapi/swag/jsonutils/adapters/testintegration/benchmarks/@v/v0.26.1.zip#/module-8-v0.26.1.zip
# Module: github.com/go-openapi/swag/jsonutils/fixtures_test@v0.26.1
#!RemoteAsset:  sha256:5b66614f5e2515d6218f9634f453995d906dc2e432cf39f5c6deb19b14e79cde
Source9:        https://proxy.golang.org/github.com/go-openapi/swag/jsonutils/fixtures_test/@v/v0.26.1.zip#/module-9-v0.26.1.zip
# Module: github.com/go-openapi/swag/loading@v0.26.1
#!RemoteAsset:  sha256:7306779307e1bfc625905674beac22a595e2ae2d6ba280d25c7174a9fd78447c
Source10:       https://proxy.golang.org/github.com/go-openapi/swag/loading/@v/v0.26.1.zip#/module-10-v0.26.1.zip
# Module: github.com/go-openapi/swag/mangling@v0.26.1
#!RemoteAsset:  sha256:6abfb3308eeaec481d0719dd417a5751f2fca4804b1a6f073a7804167b4539e0
Source11:       https://proxy.golang.org/github.com/go-openapi/swag/mangling/@v/v0.26.1.zip#/module-11-v0.26.1.zip
# Module: github.com/go-openapi/swag/netutils@v0.26.1
#!RemoteAsset:  sha256:7e04c1e469ddd12e0a145cdb6fc80dddbb288a47e142f269d44253939805045b
Source12:       https://proxy.golang.org/github.com/go-openapi/swag/netutils/@v/v0.26.1.zip#/module-12-v0.26.1.zip
# Module: github.com/go-openapi/swag/stringutils@v0.26.1
#!RemoteAsset:  sha256:966e3b38157acde404325c40a37501724283cf35833ed365d6329b1da44a21b7
Source13:       https://proxy.golang.org/github.com/go-openapi/swag/stringutils/@v/v0.26.1.zip#/module-13-v0.26.1.zip
# Module: github.com/go-openapi/swag/typeutils@v0.26.1
#!RemoteAsset:  sha256:26818b27db2b1fbbca36e5f365771499e1b9d8fade8cd92cd955d33463688103
Source14:       https://proxy.golang.org/github.com/go-openapi/swag/typeutils/@v/v0.26.1.zip#/module-14-v0.26.1.zip
# Module: github.com/go-openapi/swag/yamlutils@v0.26.1
#!RemoteAsset:  sha256:817959eb940e0829e3edd0bb9266547ba8f3a84f3537b25bc2d70b170a67fcbc
Source15:       https://proxy.golang.org/github.com/go-openapi/swag/yamlutils/@v/v0.26.1.zip#/module-15-v0.26.1.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go(github.com/josharian/intern)
BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/go-openapi/testify/enable/yaml/v2)
BuildRequires:  go(github.com/go-openapi/testify/v2/assert)
BuildRequires:  go(github.com/go-openapi/testify/v2/require)
BuildRequires:  go(github.com/mailru/easyjson)
BuildRequires:  go(github.com/mailru/easyjson/buffer)
BuildRequires:  go(github.com/mailru/easyjson/jlexer)
BuildRequires:  go(github.com/mailru/easyjson/jwriter)
BuildRequires:  go(go.yaml.in/yaml/v3)

Requires:       go(github.com/go-openapi/testify/enable/yaml/v2)
Requires:       go(github.com/go-openapi/testify/v2/require)
Requires:       go(github.com/mailru/easyjson)
Requires:       go(github.com/mailru/easyjson/buffer)
Requires:       go(github.com/mailru/easyjson/jlexer)
Requires:       go(github.com/mailru/easyjson/jwriter)
Requires:       go(go.yaml.in/yaml/v3)

%description
Package swag contains helper functions for go-openapi and go-swagger projects.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/go-openapi/swag"
cp -a "module-0/github.com/go-openapi/swag@v0.26.1/." "gopath/src/github.com/go-openapi/swag/"
install -D -p -m 0644 "module-0/github.com/go-openapi/swag@v0.26.1/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/go-openapi/swag/cmdutils"
cp -a "module-1/github.com/go-openapi/swag/cmdutils@v0.26.1/." "gopath/src/github.com/go-openapi/swag/cmdutils/"
install -D -p -m 0644 "module-1/github.com/go-openapi/swag/cmdutils@v0.26.1/LICENSE" "licenses/module-1/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/github.com/go-openapi/swag/conv"
cp -a "module-2/github.com/go-openapi/swag/conv@v0.26.1/." "gopath/src/github.com/go-openapi/swag/conv/"
install -D -p -m 0644 "module-2/github.com/go-openapi/swag/conv@v0.26.1/LICENSE" "licenses/module-2/LICENSE"

unzip -q "%{SOURCE3}" -d module-3
mkdir -p "gopath/src/github.com/go-openapi/swag/fileutils"
cp -a "module-3/github.com/go-openapi/swag/fileutils@v0.26.1/." "gopath/src/github.com/go-openapi/swag/fileutils/"
install -D -p -m 0644 "module-3/github.com/go-openapi/swag/fileutils@v0.26.1/LICENSE" "licenses/module-3/LICENSE"

unzip -q "%{SOURCE4}" -d module-4
mkdir -p "gopath/src/github.com/go-openapi/swag/jsonname"
cp -a "module-4/github.com/go-openapi/swag/jsonname@v0.26.1/." "gopath/src/github.com/go-openapi/swag/jsonname/"
install -D -p -m 0644 "module-4/github.com/go-openapi/swag/jsonname@v0.26.1/LICENSE" "licenses/module-4/LICENSE"

unzip -q "%{SOURCE5}" -d module-5
mkdir -p "gopath/src/github.com/go-openapi/swag/jsonutils"
cp -a "module-5/github.com/go-openapi/swag/jsonutils@v0.26.1/." "gopath/src/github.com/go-openapi/swag/jsonutils/"
install -D -p -m 0644 "module-5/github.com/go-openapi/swag/jsonutils@v0.26.1/LICENSE" "licenses/module-5/LICENSE"

unzip -q "%{SOURCE6}" -d module-6
mkdir -p "gopath/src/github.com/go-openapi/swag/jsonutils/adapters/easyjson"
cp -a "module-6/github.com/go-openapi/swag/jsonutils/adapters/easyjson@v0.26.1/." "gopath/src/github.com/go-openapi/swag/jsonutils/adapters/easyjson/"
install -D -p -m 0644 "module-6/github.com/go-openapi/swag/jsonutils/adapters/easyjson@v0.26.1/LICENSE" "licenses/module-6/LICENSE"

unzip -q "%{SOURCE7}" -d module-7
mkdir -p "gopath/src/github.com/go-openapi/swag/jsonutils/adapters/testintegration"
cp -a "module-7/github.com/go-openapi/swag/jsonutils/adapters/testintegration@v0.26.1/." "gopath/src/github.com/go-openapi/swag/jsonutils/adapters/testintegration/"
install -D -p -m 0644 "module-7/github.com/go-openapi/swag/jsonutils/adapters/testintegration@v0.26.1/LICENSE" "licenses/module-7/LICENSE"

unzip -q "%{SOURCE8}" -d module-8
mkdir -p "gopath/src/github.com/go-openapi/swag/jsonutils/adapters/testintegration/benchmarks"
cp -a "module-8/github.com/go-openapi/swag/jsonutils/adapters/testintegration/benchmarks@v0.26.1/." "gopath/src/github.com/go-openapi/swag/jsonutils/adapters/testintegration/benchmarks/"
install -D -p -m 0644 "module-8/github.com/go-openapi/swag/jsonutils/adapters/testintegration/benchmarks@v0.26.1/LICENSE" "licenses/module-8/LICENSE"

unzip -q "%{SOURCE9}" -d module-9
mkdir -p "gopath/src/github.com/go-openapi/swag/jsonutils/fixtures_test"
cp -a "module-9/github.com/go-openapi/swag/jsonutils/fixtures_test@v0.26.1/." "gopath/src/github.com/go-openapi/swag/jsonutils/fixtures_test/"
install -D -p -m 0644 "module-9/github.com/go-openapi/swag/jsonutils/fixtures_test@v0.26.1/LICENSE" "licenses/module-9/LICENSE"

unzip -q "%{SOURCE10}" -d module-10
mkdir -p "gopath/src/github.com/go-openapi/swag/loading"
cp -a "module-10/github.com/go-openapi/swag/loading@v0.26.1/." "gopath/src/github.com/go-openapi/swag/loading/"
install -D -p -m 0644 "module-10/github.com/go-openapi/swag/loading@v0.26.1/LICENSE" "licenses/module-10/LICENSE"

unzip -q "%{SOURCE11}" -d module-11
mkdir -p "gopath/src/github.com/go-openapi/swag/mangling"
cp -a "module-11/github.com/go-openapi/swag/mangling@v0.26.1/." "gopath/src/github.com/go-openapi/swag/mangling/"
install -D -p -m 0644 "module-11/github.com/go-openapi/swag/mangling@v0.26.1/LICENSE" "licenses/module-11/LICENSE"

unzip -q "%{SOURCE12}" -d module-12
mkdir -p "gopath/src/github.com/go-openapi/swag/netutils"
cp -a "module-12/github.com/go-openapi/swag/netutils@v0.26.1/." "gopath/src/github.com/go-openapi/swag/netutils/"
install -D -p -m 0644 "module-12/github.com/go-openapi/swag/netutils@v0.26.1/LICENSE" "licenses/module-12/LICENSE"

unzip -q "%{SOURCE13}" -d module-13
mkdir -p "gopath/src/github.com/go-openapi/swag/stringutils"
cp -a "module-13/github.com/go-openapi/swag/stringutils@v0.26.1/." "gopath/src/github.com/go-openapi/swag/stringutils/"
install -D -p -m 0644 "module-13/github.com/go-openapi/swag/stringutils@v0.26.1/LICENSE" "licenses/module-13/LICENSE"

unzip -q "%{SOURCE14}" -d module-14
mkdir -p "gopath/src/github.com/go-openapi/swag/typeutils"
cp -a "module-14/github.com/go-openapi/swag/typeutils@v0.26.1/." "gopath/src/github.com/go-openapi/swag/typeutils/"
install -D -p -m 0644 "module-14/github.com/go-openapi/swag/typeutils@v0.26.1/LICENSE" "licenses/module-14/LICENSE"

unzip -q "%{SOURCE15}" -d module-15
mkdir -p "gopath/src/github.com/go-openapi/swag/yamlutils"
cp -a "module-15/github.com/go-openapi/swag/yamlutils@v0.26.1/." "gopath/src/github.com/go-openapi/swag/yamlutils/"
install -D -p -m 0644 "module-15/github.com/go-openapi/swag/yamlutils@v0.26.1/LICENSE" "licenses/module-15/LICENSE"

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
# Go vet rejects yamlutils/yaml.go's %q format for yaml.v3 Kind; keep tests
# enabled but disable vet. - HNO3Miracle
%{__go} test %{go_test_flags_default} -vet=off "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
