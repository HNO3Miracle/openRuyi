# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ginkgo
%define go_import_path  github.com/bsm/ginkgo/v2

Name:           go-github-bsm-ginkgo-v2
Version:        2.12.0
Release:        %autorelease
Summary:        Ginkgo is a testing framework for Go designed to help you write expressive tests
License:        MIT
URL:            https://github.com/bsm/ginkgo
#!RemoteAsset:  sha256:013a67bc9dbc6972676f1fb9c721c45c099957507478009b3b74f9e48ea27eda
Source0:        https://github.com/bsm/ginkgo/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects upstream code and tests.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
This is a straight copy of the excellent Ginkgo
(http://onsi.github.io/ginkgo/) library, stripped to the bare core to be
free of third-party dependencies.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
