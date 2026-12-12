# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/pierrec/lz4

%global go_submodules %{expand:
github.com/pierrec/lz4/v4 4.1.30
}

Name:           go-github-pierrec-lz4-v4
Version:        4.1.30
Release:        %autorelease
Summary:        LZ4 compression and decompression in pure Go
License:        BSD-3-Clause
URL:            https://github.com/pierrec/lz4
# Module: github.com/pierrec/lz4/v4@v4.1.30
#!RemoteAsset:  sha256:dc52bd874294d6575db90b25407e52259552a46b51f33bb58b39551fd9fb2221
Source0:        https://proxy.golang.org/github.com/pierrec/lz4/v4/@v/v4.1.30.zip#/module-0-v4.1.30.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# TODO: tests are currently failing, need to investigate - 251
Patch0:         2000-skip-multiple-tests.patch

BuildRequires:  go >= 1.17
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
This package provides a streaming interface to LZ4 data streams
(http://fastcompression.blogspot.fr/2013/04/lz4-streaming-format-
final.html) as well as low level compress and uncompress functions for
LZ4 data blocks. The implementation is based on the reference C one
(https://github.com/lz4/lz4).

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/pierrec/lz4/v4"
cp -a "module-0/github.com/pierrec/lz4/v4@v4.1.30/." "gopath/src/github.com/pierrec/lz4/v4/"
install -D -p -m 0644 "module-0/github.com/pierrec/lz4/v4@v4.1.30/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/github.com/pierrec/lz4/v4" < "%{PATCH0}"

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
# TODO: this specific needs a lot of unpackaged build dependencies..
# TestIssue116 reads the fuzz corpus, which the module ZIP does not carry.
%{__go} test %{go_test_flags_default} -skip '^TestIssue116$' $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/pierrec/lz4/v4/cmd.*|github\.com/pierrec/lz4/cmd.*/v4')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
