# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yihong <yihong.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/go-openapi/testify

%global go_submodules %{expand:
github.com/go-openapi/testify/codegen/v2 2.8.0
github.com/go-openapi/testify/enable/colors/v2 2.8.0
github.com/go-openapi/testify/enable/yaml/v2 2.8.0
github.com/go-openapi/testify/v2 2.8.0
}

Name:           go-github-go-openapi-testify-v2
Version:        2.8.0
Release:        %autorelease
Summary:        Self-contained testify fork used by the go-openapi projects
License:        Apache-2.0
URL:            https://github.com/go-openapi/testify
# Module: github.com/go-openapi/testify/codegen/v2@v2.8.0
#!RemoteAsset:  sha256:2259ae93f9846a3820de1e2e1142a63590df5c2dbfef6e22a92424d47e73db23
Source0:        https://proxy.golang.org/github.com/go-openapi/testify/codegen/v2/@v/v2.8.0.zip#/module-0-v2.8.0.zip
# Module: github.com/go-openapi/testify/enable/colors/v2@v2.8.0
#!RemoteAsset:  sha256:f6e6b666b8f36e055c8f08800248248c5d7d62829c2423c30852a5d50ec0e6b2
Source1:        https://proxy.golang.org/github.com/go-openapi/testify/enable/colors/v2/@v/v2.8.0.zip#/module-1-v2.8.0.zip
# Module: github.com/go-openapi/testify/enable/yaml/v2@v2.8.0
#!RemoteAsset:  sha256:a5e70a4189c68268a07460828ef8c74be4b133a8ee5aa25b00ea7c9bf5abf8c4
Source2:        https://proxy.golang.org/github.com/go-openapi/testify/enable/yaml/v2/@v/v2.8.0.zip#/module-2-v2.8.0.zip
# Module: github.com/go-openapi/testify/v2@v2.8.0
#!RemoteAsset:  sha256:5e0a75713f4998ca45ba997bfeefe3ca2f27e2ca9e754aca33e16beabf131c4f
Source3:        https://proxy.golang.org/github.com/go-openapi/testify/v2/@v/v2.8.0.zip#/module-3-v2.8.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.26.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text/cases)
BuildRequires:  go(golang.org/x/text/language)
BuildRequires:  go(golang.org/x/tools/go/ast/astutil)
BuildRequires:  go(golang.org/x/tools/go/packages)
BuildRequires:  go(golang.org/x/tools/imports)

Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text/cases)
Requires:       go(golang.org/x/text/language)
Requires:       go(golang.org/x/tools/go/ast/astutil)
Requires:       go(golang.org/x/tools/go/packages)
Requires:       go(golang.org/x/tools/imports)

%description
A self-contained fork of stretchr/testify maintained by the go-openapi
project. It provides the assert and require assertion helpers (with spew
and difflib vendored internally) used by the test suites of
go-openapi/errors and go-openapi/strfmt.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/go-openapi/testify/codegen/v2"
cp -a "module-0/github.com/go-openapi/testify/codegen/v2@v2.8.0/." "gopath/src/github.com/go-openapi/testify/codegen/v2/"
install -D -p -m 0644 "module-0/github.com/go-openapi/testify/codegen/v2@v2.8.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/go-openapi/testify/enable/colors/v2"
cp -a "module-1/github.com/go-openapi/testify/enable/colors/v2@v2.8.0/." "gopath/src/github.com/go-openapi/testify/enable/colors/v2/"
install -D -p -m 0644 "module-1/github.com/go-openapi/testify/enable/colors/v2@v2.8.0/LICENSE" "licenses/module-1/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/github.com/go-openapi/testify/enable/yaml/v2"
cp -a "module-2/github.com/go-openapi/testify/enable/yaml/v2@v2.8.0/." "gopath/src/github.com/go-openapi/testify/enable/yaml/v2/"
install -D -p -m 0644 "module-2/github.com/go-openapi/testify/enable/yaml/v2@v2.8.0/LICENSE" "licenses/module-2/LICENSE"

unzip -q "%{SOURCE3}" -d module-3
mkdir -p "gopath/src/github.com/go-openapi/testify/v2"
cp -a "module-3/github.com/go-openapi/testify/v2@v2.8.0/." "gopath/src/github.com/go-openapi/testify/v2/"
install -D -p -m 0644 "module-3/github.com/go-openapi/testify/v2@v2.8.0/LICENSE" "licenses/module-3/LICENSE"
install -D -p -m 0644 "module-3/github.com/go-openapi/testify/v2@v2.8.0/NOTICE" "licenses/module-3/NOTICE"
install -D -p -m 0644 "module-3/github.com/go-openapi/testify/v2@v2.8.0/docs/doc-site/project/LICENSE.md" "licenses/module-3/docs/doc-site/project/LICENSE.md"
install -D -p -m 0644 "module-3/github.com/go-openapi/testify/v2@v2.8.0/docs/doc-site/project/NOTICE.md" "licenses/module-3/docs/doc-site/project/NOTICE.md"
install -D -p -m 0644 "module-3/github.com/go-openapi/testify/v2@v2.8.0/internal/difflib/LICENSE" "licenses/module-3/internal/difflib/LICENSE"
install -D -p -m 0644 "module-3/github.com/go-openapi/testify/v2@v2.8.0/internal/difflib/NOTICE" "licenses/module-3/internal/difflib/NOTICE"
install -D -p -m 0644 "module-3/github.com/go-openapi/testify/v2@v2.8.0/internal/spew/LICENSE" "licenses/module-3/internal/spew/LICENSE"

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
# These need go mod init with network access, or a Git checkout.
%{__go} test %{go_test_flags_default} -skip '^(TestExecute|TestGitDescribe|TestModuleVersion)$' "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
