# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           argp
%define go_import_path  github.com/tdewolff/argp
%define commit_id       9b59948ed567162620107c596d92ed56748b0ddf

Name:           go-github-tdewolff-argp
Version:        0+git20260913.9b59948
Release:        %autorelease
Summary:        Command line argument parser following the GNU standard
License:        MIT
URL:            https://github.com/tdewolff/argp
#!RemoteAsset:  sha256:6aca3238fc005df4ede5d5274e404341178b1bb1cea0581a0870d0a0f13458c9
Source0:        https://github.com/tdewolff/argp/archive/9b59948ed567.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/jmoiron/sqlx)
BuildRequires:  go(github.com/pelletier/go-toml)
BuildRequires:  go(github.com/tdewolff/test)
BuildRequires:  go(gopkg.in/yaml.v3)

Requires:       go(github.com/jmoiron/sqlx)
Requires:       go(github.com/pelletier/go-toml)
Requires:       go(gopkg.in/yaml.v3)

%description
Command line argument parser following the GNU standard.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
