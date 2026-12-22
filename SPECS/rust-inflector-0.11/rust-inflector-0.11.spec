# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name Inflector
%global full_version 0.11.4
%global pkgname inflector-0.11

Name:           rust-inflector-0.11
Version:        0.11.4
Release:        %autorelease
Summary:        Rust crate "Inflector"
License:        BSD-2-Clause
URL:            https://github.com/whatisinternet/inflector
#!RemoteAsset:  sha256:fe438c63458706e03479442743baae6c88256498e6431708f6dfc520a26515d3
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/unstable) = %{version}

%description
Snake, kebab, camel, sentence, class, title and table cases as well as ordinalize, deordinalize, demodulize, foreign key, and pluralize/singularize are supported as both traits and pure functions acting on String types.
Source code for takopackized Rust crate "Inflector"

%package     -n %{name}+heavyweight
Summary:        Adds String based inflections for Rust - feature "heavyweight" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/lazy-static) = %{version}
Requires:       crate(%{pkgname}/regex) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/heavyweight) = %{version}

%description -n %{name}+heavyweight
Snake, kebab, camel, sentence, class, title and table cases as well as ordinalize, deordinalize, demodulize, foreign key, and pluralize/singularize are supported as both traits and pure functions acting on String types.
This metapackage enables feature "heavyweight" for the Rust Inflector crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+lazy-static
Summary:        Adds String based inflections for Rust - feature "lazy_static"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(lazy-static-1/default) >= 1.2.0
Provides:       crate(%{pkgname}/lazy-static) = %{version}

%description -n %{name}+lazy-static
Snake, kebab, camel, sentence, class, title and table cases as well as ordinalize, deordinalize, demodulize, foreign key, and pluralize/singularize are supported as both traits and pure functions acting on String types.
This metapackage enables feature "lazy_static" for the Rust Inflector crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+regex
Summary:        Adds String based inflections for Rust - feature "regex"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(regex-1/default) >= 1.1.0
Provides:       crate(%{pkgname}/regex) = %{version}

%description -n %{name}+regex
Snake, kebab, camel, sentence, class, title and table cases as well as ordinalize, deordinalize, demodulize, foreign key, and pluralize/singularize are supported as both traits and pure functions acting on String types.
This metapackage enables feature "regex" for the Rust Inflector crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
