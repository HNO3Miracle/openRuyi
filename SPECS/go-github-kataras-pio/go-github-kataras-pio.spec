# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pio
%define go_import_path  github.com/kataras/pio

Name:           go-github-kataras-pio
Version:        0.0.13
Release:        %autorelease
Summary:        PIO [_Pill for Input/Output_] tries to cure headaches by solving problems where go applications use different kinds of print targets or even loggers
License:        BSD-3-Clause
URL:            https://github.com/kataras/pio
#!RemoteAsset:  sha256:8f48d3cb9f62060abdce0a6159f89433b5644de5ed7335443707fff620f94b2c
Source0:        https://github.com/kataras/pio/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
PIO [*Pill for Input/Output*] tries to cure headaches by solving
problems where go (https://golang.org) applications use different kinds
of print targets or even loggers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
