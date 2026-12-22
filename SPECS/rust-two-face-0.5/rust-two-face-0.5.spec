# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name two-face
%global full_version 0.5.1
%global pkgname two-face-0.5

Name:           rust-two-face-0.5
Version:        0.5.1
Release:        %autorelease
Summary:        Rust crate "two-face"
License:        MIT OR Apache-2.0
URL:            https://github.com/CosmicHorrorDev/two-face
#!RemoteAsset:  sha256:b285c51f8a6ade109ed4566d33ac4fb289fb5d6cf87ed70908a5eaf65e948e34
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(serde-1/default) >= 1.0.228
Requires:       crate(serde-derive-1/default) >= 1.0.228
Requires:       crate(syntect-5/dump-load) >= 5.3.0
Requires:       crate(syntect-5/parsing) >= 5.3.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "two-face"

%package     -n %{name}+syntect-default-fancy
Summary:        Extra syntax and theme definitions for syntect - feature "syntect-default-fancy"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/syntect-fancy) = %{version}
Requires:       crate(syntect-5/default-fancy) >= 5.3.0
Requires:       crate(syntect-5/dump-load) >= 5.3.0
Requires:       crate(syntect-5/parsing) >= 5.3.0
Provides:       crate(%{pkgname}/syntect-default-fancy) = %{version}

%description -n %{name}+syntect-default-fancy
This metapackage enables feature "syntect-default-fancy" for the Rust two-face crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+syntect-default-onig
Summary:        Extra syntax and theme definitions for syntect - feature "syntect-default-onig"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/syntect-onig) = %{version}
Requires:       crate(syntect-5/default-onig) >= 5.3.0
Requires:       crate(syntect-5/dump-load) >= 5.3.0
Requires:       crate(syntect-5/parsing) >= 5.3.0
Provides:       crate(%{pkgname}/syntect-default-onig) = %{version}

%description -n %{name}+syntect-default-onig
This metapackage enables feature "syntect-default-onig" for the Rust two-face crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+syntect-fancy
Summary:        Extra syntax and theme definitions for syntect - feature "syntect-fancy"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(syntect-5/dump-load) >= 5.3.0
Requires:       crate(syntect-5/parsing) >= 5.3.0
Requires:       crate(syntect-5/regex-fancy) >= 5.3.0
Provides:       crate(%{pkgname}/syntect-fancy) = %{version}

%description -n %{name}+syntect-fancy
This metapackage enables feature "syntect-fancy" for the Rust two-face crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+syntect-onig
Summary:        Extra syntax and theme definitions for syntect - feature "syntect-onig" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(syntect-5/dump-load) >= 5.3.0
Requires:       crate(syntect-5/parsing) >= 5.3.0
Requires:       crate(syntect-5/regex-onig) >= 5.3.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/syntect-onig) = %{version}

%description -n %{name}+syntect-onig
This metapackage enables feature "syntect-onig" for the Rust two-face crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
